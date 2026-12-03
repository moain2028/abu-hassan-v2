#!/usr/bin/env python3
"""بناء صور موقع «كيف الشيوخ» من صور العميل الحقيقية.

قابل لإعادة التشغيل: يقرأ المواصفات من photos_spec.py ويعيد توليد كل المخرجات.

المدخلات:
  content/media/telegram-ahlam/<قسم>/<ترتيب>-<رقم>-<وصف>.jpg   (لا يُعدَّل شيء هنا)
  content/media/site-photos/frames/v*.png  (إطارات فيديو محفوظة؛ تُستخرج مرة واحدة من الفيديو الأصلي
                                            عبر --raw-videos لأن *.mp4 خارج git)
  content/media/partners/*                 (الشعارات الرسمية)
المخرجات:
  site/src/assets/photos/<name>.jpg        (JPEG q90 بأقصى دقة، بلا تكبير)
  site/src/data/photos.ts                  (الفهرس الذي يقرأه الموقع)
  site/public/partners/<slug>(-light).(svg|webp)
  content/media/site-photos/manifest.json, فهرس صور الموقع.md, contact-sheet-*.jpg

الاستخدام:
  python3 scripts/media/build_photos.py [--raw-videos /path/to/raw] [--only photos|partners]
"""
import argparse
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from photos_spec import FRAMES, PAGES, PHOTOS  # noqa: E402

TG = ROOT / 'content/media/telegram-ahlam'
OUT_IMG = ROOT / 'site/src/assets/photos'
OUT_TS = ROOT / 'site/src/data/photos.ts'
SP = ROOT / 'content/media/site-photos'
FRAMES_DIR = SP / 'frames'
PARTNERS_IN = ROOT / 'content/media/partners'
PARTNERS_OUT = ROOT / 'site/public/partners'
ALLOWED = ('02', '03', '04', '05', '06', '07', '08', '09', '10')  # ممنوع: 00 01 11 14 15 99
VIDEO_DIR = TG / '12-فيديوهات'
CATS = ['qahwajiin', 'qahwajiyat', 'rasmi', 'kosha', 'makatib', 'shaabi', 'tumur', 'buffet', 'idda', 'taqm']
CAT_AR = {'qahwajiin': 'قهوجيين', 'qahwajiyat': 'ضيافة نسائية', 'rasmi': 'جهات رسمية وشركات',
          'kosha': 'كوش وقاعات', 'makatib': 'مكاتب ومخيمات وساحات', 'shaabi': 'ركن شعبي',
          'tumur': 'تمور وشوكولاته وورد', 'buffet': 'بوفيهات وحلا', 'idda': 'دلال وعدة', 'taqm': 'الطاقم'}
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


# ───────────────────────── إيجاد الملفات ─────────────────────────
def index_sources():
    """رقم أصلي -> مسار، من الأقسام المسموحة فقط."""
    m = {}
    for d in sorted(TG.iterdir()):
        if not d.is_dir() or d.name[:2] not in ALLOWED:
            continue
        for f in d.glob('*.jpg'):
            parts = f.name.split('-')
            if len(parts) > 2 and re.fullmatch(r'\d{3}', parts[1]):
                m[parts[1]] = f
    return m


def parse_index_scores():
    """من فهرس.md: رقم -> (التقييم، الصلاحية)."""
    out, sec = {}, None
    for line in (TG / 'فهرس.md').read_text(encoding='utf-8').splitlines():
        if line.startswith('## '):
            sec = line[3:].strip()
            continue
        if sec and line.startswith('| '):
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if not c[0].isdigit() or len(c) < 6:
                continue
            num = c[1].split('-')[1]
            if sec.startswith('12'):
                out['v' + num] = (float(c[5]) if c[5].replace('.', '').isdigit() else 3.0, 'فيديو', c[1])
            elif len(c) >= 11:
                try:
                    out[num] = (float(c[9].strip('*')), c[10], c[1])
                except ValueError:
                    pass
    return out


def video_by_num():
    return {f.name.split('-')[1]: f for f in VIDEO_DIR.glob('*.mp4')} if VIDEO_DIR.exists() else {}


def raw_video_map():
    """رقم الفيديو -> اسم الملف الأصلي في تليجرام (من الفهرس)."""
    m, sec = {}, None
    for line in (TG / 'فهرس.md').read_text(encoding='utf-8').splitlines():
        if line.startswith('## '):
            sec = line[3:].strip()
            continue
        if sec and sec.startswith('12') and line.startswith('| '):
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if c[0].isdigit():
                m[c[1].split('-')[1]] = (c[1], c[2])
    return m


def get_frame(spec, raw_dir):
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    p = FRAMES_DIR / f"{spec['key']}.png"
    vmap = raw_video_map()
    vname, vorig = vmap[spec['vid']]
    if not p.exists():
        cands = [VIDEO_DIR / vname]
        if raw_dir:
            cands.append(Path(raw_dir) / vorig)
        src = next((c for c in cands if c.exists()), None)
        if not src:
            raise SystemExit(f"إطار {spec['key']} غير محفوظ والفيديو غير موجود — مرّر --raw-videos")
        cap = cv2.VideoCapture(str(src))
        cap.set(cv2.CAP_PROP_POS_FRAMES, spec['frame'])
        ok, fr = cap.read()
        if not ok:
            raise SystemExit(f"فشل قراءة الإطار {spec['frame']} من {src}")
        cv2.imwrite(str(p), fr)
    return Image.open(p).convert('RGB'), f"12-فيديوهات/{vname}#frame={spec['frame']}"


# ───────────────────────── المعالجة ─────────────────────────
def remove_text_rows(im, rect):
    """إزالة كتابة بيضاء فوق خلفية مخططة أفقياً: قناع تباين محلي + استيفاء أفقي لكل صف."""
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    H, W = a.shape[:2]
    x0, y0, x1, y1 = rect
    X0, Y0, X1, Y1 = int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
    bg = cv2.medianBlur(g, 21)
    m = ((g.astype(np.int16) - bg.astype(np.int16)) > 18).astype(np.uint8) * 255
    mask = np.zeros_like(m)
    mask[Y0:Y1, X0:X1] = m[Y0:Y1, X0:X1]
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)), iterations=2)
    out = a.astype(np.float32)
    xs = np.arange(W)
    for y in np.where(mask.any(1))[0]:
        row = mask[y] > 0
        for c in range(3):
            out[y, row, c] = np.interp(xs[row], xs[~row], out[y, ~row, c])
    out = np.clip(out, 0, 255).astype(np.uint8)
    med = cv2.medianBlur(out, 3)
    out = np.where(mask[..., None] > 0, med, out)
    return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB)), int((mask > 0).sum())


def trim_black_bars(im, thr=14):
    """قص الأشرطة السوداء/الحواف (ستوري، فيديو عمودي)."""
    g = np.array(im.convert('L'))
    rows = np.where(g.mean(1) > thr)[0]
    cols = np.where(g.mean(0) > thr)[0]
    if len(rows) == 0 or len(cols) == 0:
        return im, (0, 0, im.width, im.height)
    box = (int(cols[0]), int(rows[0]), int(cols[-1]) + 1, int(rows[-1]) + 1)
    if box == (0, 0, im.width, im.height):
        return im, box
    return im.crop(box), box


def enhance(im):
    """تحسين خفيف موحد: توازن أبيض دافئ خفيف، تباين معتدل، تقليل ضجيج، حدة خفيفة.
    لا تغيير للتشبع ولا تدرج بني — ذهبية القهوة السعودية تبقى كما هي."""
    a = np.array(im).astype(np.float32)
    # 1) توازن أبيض: 35% نحو الرمادي العالمي ثم لمسة دفء (+1.5% أحمر، −2% أزرق)
    means = a.reshape(-1, 3).mean(0)
    gray = means.mean()
    gains = 1 + 0.35 * (gray / np.maximum(means, 1) - 1)
    if means[0] >= means[2]:
        # الصورة دافئة أصلاً (ذهب/إضاءة صفراء): لا نحيّدها — نكتفي بلمسة الدفء
        gains = np.ones(3)
    gains = np.clip(gains, 0.92, 1.08) * np.array([1.015, 1.0, 0.98])
    a = a * gains
    # 2) تباين معتدل: مد مستويات بقطع 0.4% ومزج 50%
    lo, hi = np.percentile(a, 0.4), np.percentile(a, 99.6)
    st = (a - lo) * (255.0 / max(hi - lo, 1))
    a = 0.5 * a + 0.5 * st
    a = np.clip(a, 0, 255).astype(np.uint8)
    # 3) تقليل ضجيج خفيف
    b = cv2.fastNlMeansDenoisingColored(cv2.cvtColor(a, cv2.COLOR_RGB2BGR), None, 3, 3, 5, 15)
    out = Image.fromarray(cv2.cvtColor(b, cv2.COLOR_BGR2RGB))
    # 4) حدة خفيفة
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=55, threshold=3))
    return out, dict(wb_gains=[round(float(x), 3) for x in gains], levels=[round(float(lo), 1), round(float(hi), 1)],
                     contrast_mix=0.5, denoise='nlmeans h=3', unsharp='r1.2 p55 t3')


def orient(w, h):
    r = w / h
    return 'h' if r > 1.15 else ('v' if r < 0.87 else 's')


def process(spec, im, original_rel):
    adj = {}
    wm = spec.get('wm', 'none')
    wm_state = 'none'
    if wm.startswith('removed:'):
        rect = tuple(float(x) for x in wm.split(':')[1].split(','))
        im, npx = remove_text_rows(im, rect)
        adj['watermark_rect'] = rect
        adj['watermark_pixels'] = npx
        wm_state = 'removed'
    elif wm == 'kept':
        wm_state = 'kept'
    W0, H0 = im.size
    im, bars = trim_black_bars(im)
    if bars != (0, 0, W0, H0):
        adj['trim_bars'] = bars
    W, H = im.size
    c = spec.get('crop', (0, 0, 1, 1))
    box = (round(c[0] * W), round(c[1] * H), round(c[2] * W), round(c[3] * H))
    if box != (0, 0, W, H):
        im = im.crop(box)
    im, en = enhance(im)
    adj.update(en)
    return im, box, wm_state, adj


# ───────────────────────── الشعارات ─────────────────────────
PARTNER_SRC = {
    'savola': 'صافولا للأغذية - رسمي',
    'roshn': 'مجموعة روشن - رسمي',
    'effat-university': 'جامعة عفت - رسمي',
    'casablanca': 'الدار البيضاء للخدمات الفندقية - رسمي',
    'ashraqat': 'أشرقت - رسمي',
    'ministry-hajj-umrah': 'وزارة الحج والعمرة - رسمي',
    'saudia-hajj-umrah': 'السعودية للحج والعمرة - شعار السعودية الأم - رسمي',
    'rehlat-wa-manafe': 'رحلات ومنافع للسياحة - رسمي',
    'gadreen': 'قادرين Gadreen - رسمي',
    'perfection': 'بيرفكشن PERFECTION - رسمي',
}
CREAM = '#EDE3D3'


def svg_size(text):
    import cairosvg
    png = cairosvg.svg2png(bytestring=text.encode('utf-8'))
    im = Image.open(io.BytesIO(png))
    return im.size


def svg_light(text):
    """نسخة أحادية كريمية: كل fill/stroke ملوّن -> #EDE3D3 (مع إبقاء none/الشفافية)."""
    def rep(m):
        v = m.group(2).strip()
        if v.lower() in ('none', 'transparent') or v.startswith('url('):
            return m.group(0)
        return f'{m.group(1)}{CREAM}{m.group(3)}'
    t = re.sub(r'(fill=")([^"]*)(")', rep, text)
    t = re.sub(r'(stroke=")([^"]*)(")', rep, t)
    t = re.sub(r'(fill:\s*)([^;}"]+)(\s*[;}"])', rep, t)
    t = re.sub(r'(stroke:\s*)([^;}"]+)(\s*[;}"])', rep, t)
    # مسارات بلا fill صريح ترث الأسود الافتراضي
    if 'fill=' not in t.split('>', 1)[0]:
        t = re.sub(r'<svg\b', f'<svg fill="{CREAM}"', t, count=1)
    return t


def raster_light(im):
    """PNG/WebP شفاف -> أحادي كريمي بنفس قناة الشفافية."""
    im = im.convert('RGBA')
    a = np.array(im)
    alpha = a[..., 3]
    out = np.zeros_like(a)
    out[..., 0], out[..., 1], out[..., 2] = 0xED, 0xE3, 0xD3
    out[..., 3] = alpha
    return Image.fromarray(out, 'RGBA')


def build_partners():
    PARTNERS_OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for slug, base in PARTNER_SRC.items():
        svg = PARTNERS_IN / f'{base}.svg'
        webp = PARTNERS_IN / f'{base}.webp'
        if svg.exists():
            text = svg.read_text(encoding='utf-8')
            (PARTNERS_OUT / f'{slug}.svg').write_text(text, encoding='utf-8')
            w, h = svg_size(text)
            rows.append(dict(slug=slug, file=f'{slug}.svg', source=svg.name, width=w, height=h, variant='official'))
            lt = svg_light(text)
            (PARTNERS_OUT / f'{slug}-light.svg').write_text(lt, encoding='utf-8')
            rows.append(dict(slug=slug, file=f'{slug}-light.svg', source=svg.name, width=w, height=h,
                             variant=f'monochrome {CREAM} (fill recolor)'))
        else:
            im = Image.open(webp)
            im.save(PARTNERS_OUT / f'{slug}.webp', 'WEBP', lossless=True)
            rows.append(dict(slug=slug, file=f'{slug}.webp', source=webp.name, width=im.width, height=im.height,
                             variant='official'))
            white = PARTNERS_IN / f'{base.replace(" - رسمي", "")} - نسخة بيضاء - رسمي.webp'
            if white.exists():
                wi = Image.open(white)
                wi.save(PARTNERS_OUT / f'{slug}-light.webp', 'WEBP', lossless=True)
                rows.append(dict(slug=slug, file=f'{slug}-light.webp', source=white.name, width=wi.width,
                                 height=wi.height, variant='official white (for dark bg)'))
            else:
                li = raster_light(im)
                li.save(PARTNERS_OUT / f'{slug}-light.webp', 'WEBP', lossless=True)
                rows.append(dict(slug=slug, file=f'{slug}-light.webp', source=webp.name, width=li.width,
                                 height=li.height, variant=f'monochrome {CREAM} (alpha mask)'))
    for r in rows:
        r['bytes'] = (PARTNERS_OUT / r['file']).stat().st_size
    # ورقة تحقق للشعارات على خلفيتين
    tiles = []
    for r in rows:
        p = PARTNERS_OUT / r['file']
        if p.suffix == '.svg':
            import cairosvg
            im = Image.open(io.BytesIO(cairosvg.svg2png(url=str(p), output_width=360))).convert('RGBA')
        else:
            im = Image.open(p).convert('RGBA')
        im.thumbnail((300, 150))
        tiles.append((r['file'], im, 'light' in r['file']))
    cols = 4
    sheet = Image.new('RGB', (cols * 340, ((len(tiles) + cols - 1) // cols) * 200), 'white')
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(FONT, 14)
    for i, (name, im, light) in enumerate(tiles):
        x, y = (i % cols) * 340, (i // cols) * 200
        bg = (28, 26, 22) if light else (250, 247, 240)
        d.rectangle([x, y, x + 339, y + 199], fill=bg)
        cell = Image.new('RGBA', im.size, bg + (255,))
        cell.alpha_composite(im)
        sheet.paste(cell.convert('RGB'), (x + 20, y + 15))
        d.text((x + 6, y + 178), name, fill='red', font=f)
    sheet.save(SP / 'contact-sheet-partners.jpg', quality=85)
    (SP / 'partners.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf-8')
    return rows


# ───────────────────────── الفهرس ─────────────────────────
def ts_str(s):
    return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def write_ts(entries):
    lines = ['// مولَّد بـ scripts/media/build_photos.py — لا تحرّر يدوياً',
             "import type { ImageMetadata } from 'astro';"]
    for e in entries:
        lines.append(f"import p_{e['key']} from '../assets/photos/{e['file']}';")
    lines += ['',
              "export type PhotoCat = 'qahwajiin'|'qahwajiyat'|'rasmi'|'kosha'|'makatib'|'shaabi'|'tumur'|'buffet'|'idda'|'taqm';",
              "export type Photo = { src: ImageMetadata; alt: string; cat: PhotoCat; title: string; focal: string; "
              "orient: 'h'|'v'|'s'; score: number; hero: boolean; place?: string; video?: boolean };",
              '', 'export const PHOTOS = {']
    for e in entries:
        fx, fy = e['focal']
        parts = [f"src: p_{e['key']}", f"alt: {ts_str(e['alt'])}", f"cat: '{e['cat']}'", f"title: {ts_str(e['title'])}",
                 f"focal: '{round(fx * 100)}% {round(fy * 100)}%'", f"orient: '{e['orient']}'", f"score: {e['score']:.1f}",
                 f"hero: {'true' if e['hero'] else 'false'}"]
        if e.get('place'):
            parts.append(f"place: {ts_str(e['place'])}")
        if e.get('video'):
            parts.append('video: true')
        lines.append(f"  {e['key']}: {{ {', '.join(parts)} }},")
    lines += ['} as const satisfies Record<string, Photo>;', '',
              'export type PhotoKey = keyof typeof PHOTOS;',
              'export const PHOTO_CATS: readonly PhotoCat[] = ' + json.dumps(CATS).replace('"', "'") + ';',
              'export const photosByCat = (c: PhotoCat): PhotoKey[] =>',
              '  (Object.keys(PHOTOS) as PhotoKey[]).filter((k) => PHOTOS[k].cat === c).sort((a, b) => PHOTOS[b].score - PHOTOS[a].score);',
              'export const heroPhotos = (): PhotoKey[] => (Object.keys(PHOTOS) as PhotoKey[]).filter((k) => PHOTOS[k].hero);',
              '']
    OUT_TS.write_text('\n'.join(lines), encoding='utf-8')


def contact_sheets(entries):
    for old in SP.glob('contact-sheet-[0-9]*.jpg'):
        old.unlink()
    f = ImageFont.truetype(FONT, 18)
    per = 20
    for s in range(0, len(entries), per):
        chunk = entries[s:s + per]
        cols, cw, ch = 5, 360, 330
        sheet = Image.new('RGB', (cols * cw, ((len(chunk) + cols - 1) // cols) * ch), (245, 240, 232))
        d = ImageDraw.Draw(sheet)
        for i, e in enumerate(chunk):
            im = Image.open(OUT_IMG / e['file'])
            im.thumbnail((cw - 10, ch - 40))
            x, y = (i % cols) * cw + 5, (i // cols) * ch + 5
            sheet.paste(im, (x, y))
            # نقطة التركيز
            fx, fy = e['focal']
            px, py = x + fx * im.width, y + fy * im.height
            d.ellipse([px - 5, py - 5, px + 5, py + 5], outline='red', width=2)
            tag = f"{e['key']} {e['cat']} {e['orient']}{' HERO' if e['hero'] else ''} {e['width']}x{e['height']}"
            d.text((x, y + im.height + 4), tag, fill=(160, 20, 20), font=f)
        sheet.save(SP / f'contact-sheet-{s // per + 1:02d}.jpg', quality=82)


def write_md(entries, excluded, partners):
    L = ['# فهرس صور الموقع', '',
         'مولَّد بـ `scripts/media/build_photos.py` (المواصفات في `scripts/media/photos_spec.py`). '
         'المصادر في `content/media/telegram-ahlam/` بلا تعديل. الناتج في `site/src/assets/photos/` '
         'والفهرس في `site/src/data/photos.ts`. أوراق التحقق: `contact-sheet-*.jpg` (الدائرة الحمراء = نقطة التركيز).', '',
         '## العدد لكل تصنيف', '', '| التصنيف | العدد | أفضل للهيرو/العريض | أفضل للبطاقة |', '|---|---|---|---|']
    for c in CATS:
        es = [e for e in entries if e['cat'] == c]
        h = sorted([e for e in es if e['orient'] == 'h'], key=lambda e: -e['score'])
        v = sorted([e for e in es if e['orient'] != 'h'] or es, key=lambda e: -e['score'])
        L.append(f"| {c} ({CAT_AR[c]}) | {len(es)} | {h[0]['key'] + ' — ' + h[0]['title'] if h else '—'} | "
                 f"{v[0]['key'] + ' — ' + v[0]['title'] if v else '—'} |")
    L += ['', f'**المجموع:** {len(entries)} صورة ({sum(1 for e in entries if e.get("video"))} منها إطارات فيديو).', '',
          '## العلامات المائية', '']
    from collections import Counter
    cnt = Counter(e['watermark'] for e in entries)
    L.append(f"أزيلت: {cnt.get('removed', 0)} · قُصّت: {cnt.get('cropped', 0)} · بقيت: {cnt.get('kept', 0)} · بلا علامة: {cnt.get('none', 0)}")
    for e in entries:
        if e['watermark'] in ('removed', 'kept', 'cropped'):
            L.append(f"- `{e['key']}`: {e['watermark']} — {e.get('note') or ''}")
    L += ['', '## كل الصور', '',
          '| المفتاح | الملف | التصنيف | الاتجاه | هيرو | الأبعاد | التقييم | العلامة | العنوان | الوصف البديل (alt) | المكان | الأصل | القص | ملاحظة |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for e in entries:
        L.append(f"| {e['key']} | {e['file']} | {e['cat']} | {e['orient']} | {'✓' if e['hero'] else ''} | "
                 f"{e['width']}×{e['height']} | {e['score']:.1f} | {e['watermark']} | {e['title']} | {e['alt']} | "
                 f"{e.get('place') or ''} | {e['original']} | {list(e['crop'])} | {e.get('note') or ''} |")
    L += ['', '## ما استُبعد ولماذا', '', '- **أقسام ممنوعة بالكامل:** 00 و01-خام، 11 (أبو محسن مع لاعبين)، 14 (مراجع الشعار)، 15 (حسابات ثانية)، 99 (مكررات)، وكل ما صلاحيته «لا تصلح» (منها صور ختم ميقاف).',
          '- **مرشحون (هيرو/بطاقة/معرض ≥ 3.2) لم يُختاروا:**']
    for n, why in excluded:
        L.append(f'  - {n}: {why}')
    L += ['', '## شعارات الشركاء (`site/public/partners/`)', '', '| الملف | المصدر | الأبعاد | النوع | الحجم |', '|---|---|---|---|---|']
    for r in partners:
        L.append(f"| {r['file']} | {r['source']} | {r['width']}×{r['height']} | {r['variant']} | {r['bytes']:,} B |")
    L += ['', 'ملاحظة: «السعودية للحج والعمرة» = شعار «السعودية» الأم (لا ملف رسمي للذراع)، و«قادرين» متتبَّع من لوحة رعاة مؤتمر الحج — الثقة متوسطة كما في جدول المصادر. تأكيد الشراكات قبل النشر مطلوب من أبو محسن.', '']
    (SP / 'فهرس صور الموقع.md').write_text('\n'.join(L), encoding='utf-8')


EXCLUDED = [
    ('t010', 'أسماء الضيوف مطبوعة على الكروت فوق المقاعد وتُقرأ — تحتاج تمويهاً؛ يكفي t011 و t009 لنفس المشهد'),
    ('v096b / v185', 'إطارات فيديو 464px؛ v185 يكرر t183 بدقة أقل'),
    ('t030', 'لقطة من فيديو بجودة متوسطة؛ سقف الورد مغطى بإطار v105 الأوضح'),
    ('t184', 'كرت سعر أبيض ظاهر على الصحن'),
    ('t186', 'يد رجل تمسك الصينية وتقييم 3.2؛ t183 أنظف لنفس الموضوع'),
    ('t070', 'نسخة أبعد من t072 واسم المحل على الشريطة أوضح'),
    ('t068', 'نسخة ثانية شبه مطابقة لـ t067'),
    ('t090', 'نسخة ثانية شبه مطابقة لـ t089'),
    ('t121', 'نسخة جانبية من t120'),
    ('t092 / t093 / t094 / t069', 'لقطات تجهيز على رخامة المطبخ مكررة الموضوع مع t067 و t038 — أبقينا الأوضح'),
    ('t035 / t056 / t060 / t062 / t074', 'أطقم فناجين بالكرتون (مخزون) — لا تخدم صفحة خدمة'),
    ('t037 / t042 / t066', 'تقييم 3.2 وموضوع مكرر مع صواني أوضح'),
    ('t124', 'لقطة ستوري بإطار وأعلاها خلفية فاضية — ضعيفة بعد القص'),
    ('t005', 'شعار محل الورد واضح بالخلفية ويصعب قصه دون قطع الورد'),
    ('t006 / t158', 'شخص يحمل الورد (وجه جزئي) وتقييم 3.2'),
    ('t084 / t106 / t107', 'تقييم 3.2؛ 107 ليلية معتمة وعليها كتابة'),
    ('t027 / t032', 'قاعات تحت التجهيز (سلالم وكراتين) وتقييم 3.2'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--raw-videos', default=os.environ.get('RAW_VIDEOS', '/tmp/opencode/raw'))
    ap.add_argument('--only', choices=['photos', 'partners'])
    args = ap.parse_args()
    SP.mkdir(parents=True, exist_ok=True)
    partners = build_partners() if args.only != 'photos' else json.loads((SP / 'partners.json').read_text())
    if args.only == 'partners':
        print(json.dumps(partners, ensure_ascii=False, indent=1))
        return
    OUT_IMG.mkdir(parents=True, exist_ok=True)
    srcs = index_sources()
    scores = parse_index_scores()
    entries, names = [], set()
    for spec in PHOTOS + FRAMES:
        key = spec['key']
        is_video = key.startswith('v')
        if is_video:
            im, original = get_frame(spec, args.raw_videos)
            score = scores.get('v' + spec['vid'], (3.0,))[0]
        else:
            num = key[1:]
            path = srcs.get(num)
            if not path:
                raise SystemExit(f'{key}: المصدر غير موجود في الأقسام المسموحة')
            if scores.get(num, (0, ''))[1] == 'لا تصلح':
                raise SystemExit(f'{key}: صلاحيته «لا تصلح» في الفهرس')
            im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
            original = str(path.relative_to(TG))
            score = scores[num][0]
        name = spec['name']
        if 'jeddah' not in name and spec.get('place') == 'جدة':
            name += '-jeddah'
        assert name not in names, name
        names.add(name)
        out, box, wm, adj = process(spec, im, original)
        fname = f'{name}.jpg'
        out.save(OUT_IMG / fname, 'JPEG', quality=90, optimize=True, progressive=True, subsampling=0)
        w, h = out.size
        o = orient(w, h)
        hero = bool(spec.get('hero')) and o == 'h'
        e = dict(key=key, file=fname, original=original, crop=box, focal=spec['focal'], watermark=wm, adjustments=adj,
                 width=w, height=h, bytes=(OUT_IMG / fname).stat().st_size, alt=spec['alt'], title=spec['title'],
                 cat=spec['cat'], score=score, hero=hero, orient=o, place=spec.get('place'), video=is_video,
                 note=spec.get('note'), pages=PAGES[spec['cat']] + (['/'] if hero else []) + ['/gallery'])
        entries.append(e)
        print(f"{key:6} {o} {'H' if hero else ' '} {w}x{h} {wm:7} {fname}")
    # حذف ملفات قديمة لم تعد في المواصفات
    keep = {e['file'] for e in entries}
    for f in OUT_IMG.glob('*.jpg'):
        if f.name not in keep:
            f.unlink()
    write_ts(entries)
    man = [dict(key=e['key'], file=f"site/src/assets/photos/{e['file']}", original=e['original'],
                crop_box=list(e['crop']), focal=[round(e['focal'][0], 3), round(e['focal'][1], 3)],
                watermark=e['watermark'], adjustments=e['adjustments'], width=e['width'], height=e['height'],
                bytes=e['bytes'], alt=e['alt'], title=e['title'], cat=e['cat'], score=e['score'], hero=e['hero'],
                orient=e['orient'], place=e['place'], video=e['video'], note=e['note'], suggested_pages=e['pages'])
           for e in entries]
    (SP / 'manifest.json').write_text(json.dumps(dict(generated_by='scripts/media/build_photos.py', count=len(man),
                                                      photos=man, partners=partners), ensure_ascii=False, indent=2),
                                      encoding='utf-8')
    contact_sheets(entries)
    write_md(entries, EXCLUDED, partners)
    print(len(entries), 'photos')


if __name__ == '__main__':
    main()
