#!/usr/bin/env python3
"""build_logo.py — يعيد بناء هوية «كيف الشيوخ» كاملة من source.jpg.

التشغيل:  python3 build_logo.py            (من أي مكان)
المتطلبات: python3 + numpy, opencv, Pillow, cairosvg ; potrace ; google-chrome (لصورة OG فقط)

المراحل:
 1) فصل الألوان: unmixing خطي لكل بكسل كخليط من (خلفية كريمية، حبر، ذهبي) -> قناتا alpha.
 2) تكبير ×3 بـ LANCZOS ثم تنعيم خفيف ثم عتبة 0.5 ثم إزالة الشوائب.
 3) فصل المكونات (الرجل+القوس / النص) بالمكونات المتصلة، وسدّ فجوة القوس في نسخة الأيقونة فقط.
 4) potrace لكل قناع -> SVG بطبقتين gold/ink، ثم كل النسخ اللونية والـ PNG والأيقونات وOG.
"""
import os, re, io, json, shutil, subprocess, tempfile
import numpy as np, cv2
from PIL import Image
import cairosvg

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.expanduser('~/repos/abu-hassan/site/public')
FONT = os.path.join(SITE, 'fonts/amiri-700.woff2')
S = 3                      # عامل التكبير قبل التتبع
PAD = 24                   # هامش حول الرسم (بكسل المصدر)

INK = '#1A1A1C'; GOLD = '#C0965C'; CREAM = '#FBF3E6'; CHAR = '#120F0D'; INK_ON_DARK = '#F3EBDD'
GRAD = [('0', '#F1D9A8'), ('0.5', '#C9A063'), ('1', '#9C7440')]

for d in ('svg', 'png', 'icons', 'og', 'check', 'work'):
    os.makedirs(os.path.join(ROOT, d), exist_ok=True)
P = lambda *a: os.path.join(ROOT, *a)

# ---------------------------------------------------------------- 1) separation
def separate():
    im = cv2.imread(P('source.jpg'))[..., ::-1].astype(np.float32)
    im = cv2.bilateralFilter(im, 5, 20, 3)          # إزالة ضجيج JPEG مع حفظ الحواف
    bg = np.array([252, 244, 231.]); ink = np.array([24, 25, 27.]); gold = np.array([192, 150, 92.])
    M = np.stack([ink - bg, gold - bg], 1)
    X = (im.reshape(-1, 3) - bg) @ np.linalg.pinv(M).T
    X = np.clip(X, 0, 1).reshape(im.shape[0], im.shape[1], 2)
    s = X.sum(2, keepdims=True); X = np.where(s > 1, X / np.maximum(s, 1e-6), X)
    return X[..., 0], X[..., 1]

def up_mask(a, min_area):
    a = cv2.resize(a, None, fx=S, fy=S, interpolation=cv2.INTER_LANCZOS4)
    a = cv2.GaussianBlur(a, (0, 0), 1.8)
    m = (a > 0.5).astype(np.uint8)
    # إزالة الشوائب الصغيرة (أجسام وثقوب)
    for inv in (False, True):
        mm = 1 - m if inv else m
        n, lab, st, _ = cv2.connectedComponentsWithStats(mm, 8 if not inv else 4)
        small = np.where(st[:, 4] < min_area)[0]
        small = small[small != 0] if not inv else small[(small != 0)]
        kill = np.isin(lab, small)
        m[kill] = 0 if not inv else 1
    return m

# ---------------------------------------------------------------- 2) potrace
def trace(mask):
    """يعيد قائمة path d (إحداثيات بكسل ×S، محور y مقلوب يعالج بـ transform)."""
    with tempfile.TemporaryDirectory() as t:
        Image.fromarray(((1 - mask) * 255).astype(np.uint8)).convert('1').save(f'{t}/m.pbm')
        subprocess.run(['potrace', '-s', '-u', '1', '--turdsize', '8', '--alphamax', '1.0',
                        '--opttolerance', '0.3', f'{t}/m.pbm', '-o', f'{t}/m.svg'], check=True)
        svg = open(f'{t}/m.svg').read()
    ds = re.findall(r'<path d="([^"]+)"', svg)
    return [re.sub(r'\s+', ' ', d).strip() for d in ds]

def write_paths(ds_raw, H, dx, dy):
    """نسخة صحيحة من الكاتب: تتبع نقطة بداية كل subpath بعد z."""
    paths = []
    for d in ds_raw:
        toks = re.findall(r'[MmLlCcZz]|-?\d+(?:\.\d+)?', d)
        segs = []; i = 0; cmd = None; cx = cy = sx = sy = 0.0
        while i < len(toks):
            t = toks[i]
            if t.isalpha():
                cmd = t; i += 1
                if cmd in 'Zz': segs.append(('Z',)); cx, cy = sx, sy
                continue
            if cmd in 'Mm':
                x, y = float(toks[i]), float(toks[i + 1]); i += 2
                if cmd == 'm' and segs: x += cx; y += cy
                cx = sx = x; cy = sy = y; segs.append(('M', x, y)); cmd = 'l' if cmd == 'm' else 'L'
            elif cmd in 'Ll':
                x, y = float(toks[i]), float(toks[i + 1]); i += 2
                if cmd == 'l': x += cx; y += cy
                cx, cy = x, y; segs.append(('L', x, y))
            else:
                v = [float(z) for z in toks[i:i + 6]]; i += 6
                if cmd == 'c': v = [v[0] + cx, v[1] + cy, v[2] + cx, v[3] + cy, v[4] + cx, v[5] + cy]
                cx, cy = v[4], v[5]; segs.append(('C', *v))
        tr = lambda x, y: (round(x / S - dx, 1), round((H - y) / S - dy, 1))
        def num(v):
            t = ('%.1f' % v)
            if t.endswith('.0'): t = t[:-2]
            if t == '-0': t = '0'
            if t.startswith('0.'): t = t[1:]
            if t.startswith('-0.'): t = '-' + t[2:]
            return t
        def join(ns):
            o = ''
            for n in ns:
                t = num(n)
                o += t if (o == '' or t.startswith('-') or (t.startswith('.') and '.' in o.split(' ')[-1].split('-')[-1])) else ' ' + t
            return o
        out = []; px = py = 0.0; spx = spy = 0.0; first = True
        for sg in segs:
            if sg[0] == 'Z':
                out.append('z'); px, py = spx, spy; continue
            if sg[0] == 'M':
                X, Y = tr(sg[1], sg[2])
                out.append(('M' + join([X, Y])) if first else ('m' + join([X - px, Y - py])))
                first = False; px, py = X, Y; spx, spy = X, Y
            elif sg[0] == 'L':
                X, Y = tr(sg[1], sg[2]); out.append('l' + join([X - px, Y - py])); px, py = X, Y
            else:
                a = tr(sg[1], sg[2]); b = tr(sg[3], sg[4]); c = tr(sg[5], sg[6])
                out.append('c' + join([a[0] - px, a[1] - py, b[0] - px, b[1] - py, c[0] - px, c[1] - py]))
                px, py = c
        paths.append(''.join(out))
    return paths

# ---------------------------------------------------------------- 3) split + arc bridge
def bridge_arc(gold):
    """يسد فجوة القوس الذهبي (حيث يمر ألف ولام النص) لنسخة الأيقونة بدون نص."""
    g = gold.copy(); h, w = g.shape
    xs_l = np.arange(900 * S, 1016 * S); xs_r = np.arange(1118 * S, 1240 * S)
    top, bot, X = [], [], []
    for x in np.r_[xs_l, xs_r][::3]:
        ys = np.where(g[1330 * S:1430 * S, x])[0]
        if len(ys): X.append(x); top.append(ys.min() + 1330 * S); bot.append(ys.max() + 1330 * S)
    pt = np.polyfit(X, top, 2); pb = np.polyfit(X, bot, 2)
    for x in range(1010 * S, 1125 * S):
        y0 = int(round(np.polyval(pt, x))); y1 = int(round(np.polyval(pb, x)))
        g[y0:y1 + 1, x] = 1
    return g

def split_ink(ink):
    n, lab, st, _ = cv2.connectedComponentsWithStats(ink, 8)
    text_ids = [k for k in range(1, n) if st[k, 1] >= 1255 * S]
    text = np.isin(lab, text_ids).astype(np.uint8)
    return ink * (1 - text), text

def bbox(*ms):
    m = np.zeros_like(ms[0])
    for a in ms: m |= a
    ys, xs = np.where(m)
    return xs.min() / S, ys.min() / S, (xs.max() + 1) / S, (ys.max() + 1) / S

# ---------------------------------------------------------------- 4) svg writer
def grad_def(gid, x0, y0, x1, y1):
    st = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in GRAD)
    return (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x0:.0f}" y1="{y0:.0f}" '
            f'x2="{x1:.0f}" y2="{y1:.0f}">{st}</linearGradient>')

SCHEMES = {
    # name: (gold fill, ink fill, background or None)
    'original':       (GOLD, INK, None),
    'original-cream': (GOLD, INK, CREAM),
    'gold-on-dark':   ('grad', INK_ON_DARK, None),
    'gold':           ('grad', 'grad', None),
    'mono-dark':      (INK, INK, None),
    'mono-light':     (CREAM, CREAM, None),
}

def make_svg(layers, W, H, scheme, title, extra_groups=None):
    """layers: list of (layer_name, [paths], (tx,ty,scale))"""
    gf, inf, bgc = SCHEMES[scheme]
    defs = ''
    if 'grad' in (gf, inf):
        defs = '<defs>' + grad_def('ksg', 0, 0, W * 0.35, H) + '</defs>'
    fill = lambda f: 'url(#ksg)' if f == 'grad' else f
    body = ''
    if bgc: body += f'<rect width="{W:g}" height="{H:g}" fill="{bgc}"/>'
    for name, paths, (tx, ty, sc) in layers:
        if not paths: continue
        f = fill(gf if name == 'gold' else inf)
        tr = '' if (tx, ty, sc) == (0, 0, 1) else f' transform="translate({tx:g} {ty:g}){" scale(%g)" % sc if sc != 1 else ""}"'
        gid = name if name in ('gold', 'ink') else name
        body += f'<g id="{gid}" fill="{f}"{tr}><path d="{" ".join(paths)}"/></g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H:g}" width="{W:g}" height="{H:g}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{defs}{body}</svg>\n')

def render(svg, width=None, height=None):
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=width, output_height=height)
    return Image.open(io.BytesIO(png)).convert('RGBA')

# ---------------------------------------------------------------- main
def main():
    ai, ag = separate()
    ink = up_mask(ai, 30); gold = up_mask(ag, 30)
    Hb = ink.shape[0]
    man_ink, text_ink = split_ink(ink)
    gold_icon = bridge_arc(gold)

    comp = {}
    # full
    x0, y0, x1, y1 = bbox(ink, gold)
    fx, fy = np.floor(x0 - PAD), np.floor(y0 - PAD); FW, FH = np.ceil(x1 + PAD) - fx, np.ceil(y1 + PAD) - fy
    comp['full'] = dict(W=FW, H=FH, layers=[('gold', write_paths(trace(gold), Hb, fx, fy), (0, 0, 1)),
                                            ('ink', write_paths(trace(ink), Hb, fx, fy), (0, 0, 1))], off=(fx, fy))
    # icon
    x0, y0, x1, y1 = bbox(man_ink, gold_icon)
    ix, iy = np.floor(x0 - PAD), np.floor(y0 - PAD); IW, IH = np.ceil(x1 + PAD) - ix, np.ceil(y1 + PAD) - iy
    icon_gold = write_paths(trace(gold_icon), Hb, ix, iy); icon_ink = write_paths(trace(man_ink), Hb, ix, iy)
    comp['icon'] = dict(W=IW, H=IH, layers=[('gold', icon_gold, (0, 0, 1)), ('ink', icon_ink, (0, 0, 1))])
    # wordmark
    x0, y0, x1, y1 = bbox(text_ink)
    wx, wy = np.floor(x0 - PAD), np.floor(y0 - PAD); WW, WH = np.ceil(x1 + PAD) - wx, np.ceil(y1 + PAD) - wy
    word = write_paths(trace(text_ink), Hb, wx, wy)
    comp['wordmark'] = dict(W=WW, H=WH, layers=[('ink', word, (0, 0, 1))])
    # horizontal (RTL: الأيقونة يمين، النص يسار). النص بارتفاع 62% من الأيقونة، مركز عمودياً.
    tw_scale = (IH * 0.62) / WH
    gap = IH * 0.06
    tW, tH = WW * tw_scale, WH * tw_scale
    HW = tW + gap + IW; HH = IH
    ty = (HH - tH) / 2 + HH * 0.03
    comp['horizontal'] = dict(W=round(HW), H=HH, layers=[
        ('gold', icon_gold, (round(tW + gap, 1), 0, 1)), ('ink', icon_ink, (round(tW + gap, 1), 0, 1)),
        ('wordmark', word, (0, round(ty, 1), round(tw_scale, 4)))])

    titles = {'full': 'كيف الشيوخ', 'icon': 'كيف الشيوخ — أيقونة', 'wordmark': 'كيف الشيوخ', 'horizontal': 'كيف الشيوخ'}
    svgs = {}
    for c, d in comp.items():
        for sch in SCHEMES:
            s = make_svg(d['layers'], d['W'], d['H'], sch, titles[c])
            svgs[(c, sch)] = s
            open(P('svg', f'ks-{c}-{sch}.svg'), 'w').write(s)

    # ---- PNGs
    for c in ('full', 'horizontal', 'icon'):
        for sch in ('original', 'gold-on-dark', 'mono-dark', 'mono-light'):
            for w in (1024, 2048):
                render(svgs[(c, sch)], width=w).save(P('png', f'ks-{c}-{sch}-{w}.png'), optimize=True)

    # ---- site/brand
    sb = os.path.join(SITE, 'brand'); os.makedirs(sb, exist_ok=True)
    m = {'ks-full-original.svg': ('full', 'original'), 'ks-full-gold-on-dark.svg': ('full', 'gold-on-dark'),
         'ks-full-gold.svg': ('full', 'gold'), 'ks-full-mono-dark.svg': ('full', 'mono-dark'),
         'ks-full-mono-light.svg': ('full', 'mono-light'),
         'ks-horizontal-gold-on-dark.svg': ('horizontal', 'gold-on-dark'),
         'ks-horizontal-original.svg': ('horizontal', 'original'), 'ks-horizontal-gold.svg': ('horizontal', 'gold'),
         'ks-icon-gold-on-dark.svg': ('icon', 'gold-on-dark'), 'ks-icon-original.svg': ('icon', 'original'),
         'ks-icon-gold.svg': ('icon', 'gold'),
         'ks-wordmark-gold.svg': ('wordmark', 'gold'), 'ks-wordmark-ink.svg': ('wordmark', 'original')}
    for fn, k in m.items():
        open(os.path.join(sb, fn), 'w').write(svgs[k])

    # ---- favicon / app icons
    build_icons(comp, man_ink, gold_icon, Hb)
    # ---- OG
    build_og(svgs[('full', 'gold-on-dark')], comp['full'])
    # ---- verification
    stats = verify(svgs[('full', 'original')], comp['full'], ink, gold)
    compare(svgs)
    sizes = {k: (comp[k]['W'], comp[k]['H']) for k in comp}
    json.dump(dict(iou=stats, viewbox={k: [float(v[0]), float(v[1])] for k, v in sizes.items()}),
              open(P('check', 'stats.json'), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps(stats), sizes)

# ---------------------------------------------------------------- icons
def favicon_svg(man_ink, gold_icon, Hb, sch='dark'):
    """أيقونة مبسطة للأحجام الصغيرة: الدلة + انسياب القهوة + الفنجال (مكوّن ذهبي واحد متصل)
    بلمعات مملوءة، داخل دائرة فحمية بإطار ذهبي. الوجه لا يُقرأ تحت 48px لذا استُبعد."""
    n, lab, st, _ = cv2.connectedComponentsWithStats(gold_icon, 8)
    k = max(range(1, n), key=lambda i: st[i, 4] if st[i, 0] <= 925 * S <= st[i, 0] + st[i, 2] and st[i, 1] < 800 * S else 0)
    d = (lab == k).astype(np.uint8)
    inv = 1 - d; m, l2, s2, _ = cv2.connectedComponentsWithStats(inv, 4)
    for j in range(1, m):
        if s2[j, 4] < 4000 * S * S: d[l2 == j] = 1
    x, y, w, h = cv2.boundingRect(d); x, y, w, h = x / S, y / S, w / S, h / S
    paths = write_paths(trace(d), Hb, 0, 0)
    sc = 640 / max(w, h); cx, cy = x + w / 2, y + h / 2
    st_ = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in GRAD)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">'
            f'<title>كيف الشيوخ</title><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" '
            f'x1="250" y1="80" x2="760" y2="960">{st_}</linearGradient></defs>'
            f'<circle cx="512" cy="512" r="500" fill="{CHAR}"/>'
            f'<circle cx="512" cy="512" r="466" fill="none" stroke="url(#g)" stroke-width="52"/>'
            f'<path fill="url(#g)" transform="translate(512 522) scale({sc:.4f}) translate({-cx:.1f} {-cy:.1f})" '
            f'd="{" ".join(paths)}"/></svg>\n')

def app_icon(comp, size, safe, bg=CHAR, scheme='gold-on-dark'):
    """أيقونة الرجل+القوس كاملة على مربع فحمي؛ safe = نسبة الهامش من كل جهة."""
    d = comp['icon']
    inner = size * (1 - 2 * safe)
    sc = inner / max(d['W'], d['H'])
    s = make_svg(d['layers'], d['W'], d['H'], scheme, 'كيف الشيوخ')
    im = render(s, width=int(round(d['W'] * sc)))
    canvas = Image.new('RGBA', (size, size), bg)
    canvas.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2))
    return canvas.convert('RGB')

def build_icons(comp, man_ink, gold_icon, Hb):
    fav = favicon_svg(man_ink, gold_icon, Hb)
    open(P('icons', 'favicon.svg'), 'w').write(fav)
    big = render(fav, width=1024)
    def fav_px(n):
        # تصغير متدرج بجودة عالية من 1024
        return big.resize((n, n), Image.LANCZOS)
    fav_px(32).save(P('icons', 'favicon-32.png')); fav_px(16).save(P('icons', 'favicon-16.png'))
    fav_px(48).save(P('icons', 'favicon-48.png'))
    big.save(P('icons', 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
    # الأيقونة الكاملة (رجل+قوس) لأيقونات التطبيقات
    app_icon(comp, 180, 0.10).save(P('icons', 'apple-touch-icon.png'))
    app_icon(comp, 192, 0.08).save(P('icons', 'icon-192.png'))
    app_icon(comp, 512, 0.08).save(P('icons', 'icon-512.png'))
    app_icon(comp, 512, 0.20).save(P('icons', 'icon-maskable-512.png'))
    for fn in ('favicon.svg', 'favicon-32.png', 'favicon-16.png', 'favicon.ico', 'apple-touch-icon.png',
               'icon-192.png', 'icon-512.png', 'icon-maskable-512.png'):
        shutil.copy(P('icons', fn), os.path.join(SITE, fn))

# ---------------------------------------------------------------- OG
def build_og(full_god_svg, d):
    h_logo = 430
    w_logo = d['W'] * h_logo / d['H']
    html = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Amiri;src:url("file://{FONT}") format("woff2");font-weight:700}}
html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}
body{{background:radial-gradient(ellipse 70% 80% at 50% 42%,#2a211a 0%,#1a1511 55%,{CHAR} 100%);
display:flex;flex-direction:column;align-items:center;justify-content:center}}
.logo{{width:{w_logo:.0f}px;height:{h_logo}px}} .logo svg{{width:100%;height:100%}}
p{{font-family:Amiri;font-weight:700;font-size:30px;color:#D9BD8A;margin:26px 0 0;letter-spacing:0}}
.rule{{width:520px;height:1px;background:linear-gradient(90deg,transparent,#C9A06388,transparent);margin-top:18px}}
</style></head><body><div class="logo">{full_god_svg}</div><div class="rule"></div>
<p>ضيافة سعودية للمناسبات — جدة · مكة · الرياض · الطائف · الشرقية</p></body></html>'''
    hp = P('work', 'og.html'); open(hp, 'w').write(html)
    out = P('work', 'og.png')
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    '--allow-file-access-from-files', '--force-device-scale-factor=1',
                    '--window-size=1200,630', '--virtual-time-budget=3000', f'--screenshot={out}', f'file://{hp}'],
                   check=True, capture_output=True)
    im = Image.open(out).convert('RGB').crop((0, 0, 1200, 630))
    im.save(P('og', 'og-default.jpg'), quality=90, optimize=True, progressive=True)
    os.makedirs(os.path.join(SITE, 'og'), exist_ok=True)
    shutil.copy(P('og', 'og-default.jpg'), os.path.join(SITE, 'og', 'og-default.jpg'))

# ---------------------------------------------------------------- verify
def verify(svg, d, ink, gold):
    """يعرض SVG الكامل بدقة المصدر ويحسب IoU مقابل القناع الأصلي (×1)."""
    fx, fy = d['off']
    W, H = int(d['W']), int(d['H'])
    im = np.array(render(svg, width=W * 2))  # ×2 لعدّ دقيق
    a = im[..., 3] > 127
    rgb = im[..., :3].astype(int)
    is_ink = a & (rgb.sum(2) < 200); is_gold = a & ~is_ink
    def ref(m):
        r = cv2.resize(m.astype(np.float32), None, fx=2 / S, fy=2 / S, interpolation=cv2.INTER_AREA) > 0.5
        return r[int(fy * 2):int(fy * 2) + H * 2, int(fx * 2):int(fx * 2) + W * 2]
    ri, rg = ref(ink), ref(gold)
    iou = lambda p, q: float((p & q).sum() / max((p | q).sum(), 1))
    # مقابل الأقنعة الخام بعتبة 0.5 على المصدر مباشرة (دون تكبير)
    return dict(ink=round(iou(is_ink, ri), 4), gold=round(iou(is_gold, rg), 4), all=round(iou(a, ri | rg), 4))

def compare(svgs):
    H = 600
    tiles = []
    src = Image.open(P('source.jpg')).convert('RGB'); src = src.resize((H, H), Image.LANCZOS); tiles.append(src)
    def on(bg, svg, h=H, w=None):
        im = render(svg, height=int(h * 0.9))
        W = w or max(H, im.width + 40)
        t = Image.new('RGBA', (W, H), bg); t.alpha_composite(im, ((W - im.width) // 2, (H - im.height) // 2))
        return t.convert('RGB')
    tiles.append(on(CREAM, svgs[('full', 'original')]))
    tiles.append(on(CHAR, svgs[('full', 'gold-on-dark')]))
    hz = render(svgs[('horizontal', 'gold-on-dark')], height=160)
    t = Image.new('RGB', (max(H, hz.width + 60), H), CHAR); t.paste(hz, ((t.width - hz.width) // 2, 120), hz)
    hz2 = render(svgs[('horizontal', 'gold-on-dark')], height=52)
    t.paste(hz2, ((t.width - hz2.width) // 2, 360), hz2)
    tiles.append(t)
    fav = Image.new('RGB', (H, H), '#2b2b2b')
    f32 = Image.open(P('icons', 'favicon-32.png')).convert('RGBA').resize((256, 256), Image.NEAREST)
    f16 = Image.open(P('icons', 'favicon-16.png')).convert('RGBA').resize((128, 128), Image.NEAREST)
    fav.paste(f32, (40, 170), f32); fav.paste(f16, (330, 230), f16)
    f1 = Image.open(P('icons', 'favicon-32.png')).convert('RGBA'); fav.paste(f1, (500, 280), f1)
    a = Image.open(P('icons', 'apple-touch-icon.png')).convert('RGB').resize((120, 120)); fav.paste(a, (40, 450))
    tiles.append(fav)
    Wt = sum(t.width for t in tiles) + 10 * (len(tiles) - 1)
    out = Image.new('RGB', (Wt, H), 'white'); x = 0
    for t in tiles: out.paste(t, (x, 0)); x += t.width + 10
    out.save(P('check', 'compare.png'))

if __name__ == '__main__':
    main()
