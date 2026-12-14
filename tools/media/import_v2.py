#!/usr/bin/env python3
"""استيراد صور حزمة v2 (الأجزاء 01–10) إلى الموقع — الجولة 3، قرار المالك 2026-12-14: «لا تستبعد أي صورة».

المدخل : مجلد الأجزاء بعد فك الضغط (افتراضي /tmp/parts/x) + جدول تدقيق Gemini
         docs/research/gemini-2026-12-14/images-audit-parts-01-10.csv (alt، title، section المصحّح، score، issues).
المخرج : site/src/assets/photos/v2-<name>.jpg  (JPEG q88، أقصى ضلع 1600px — لا يُنشر الأصل بدقته الكاملة)
         site/src/data/photos-v2.ts             (فهرس مولَّد — لا تحرّر يدوياً)
القواعد:
  - صورة واحدة لكل بصمة MD5 (النسخ المكررة بين المجلدات تُدمج)، وتُتخطّى الصور الموجودة أصلاً في الموقع (dHash ≤ 10).
  - لا استبعاد إلا ما يُظهر لافتات جهات حذفها المالك بالاسم (3 صور) — قرار المالك 2026-12-14 بحذف تلك الجهات.
  - الترتيب بالأولوية: التقييم، ثم صلاحية الغلاف، ثم النظافة (الصور ذات العلامة المائية/الشرائط في آخر القائمة).
  - تحسين خفيف لصور التوثيق وكبار الشخصيات: قص الشرائط السوداء، توازن تلقائي، حدّة خفيفة — بلا أي تعديل للوجوه.
  - أسماء الأشخاص: تُكتب فقط كما وردت في جدول المالك/Gemini؛ «يلزم تأكيد الاسم» ← وصف بلا اسم.
"""
import csv, hashlib, re, sys, json
from pathlib import Path
from PIL import ImageEnhance, Image, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/parts/x')
CSV = ROOT / 'docs/research/gemini-2026-12-14/images-audit-parts-01-10.csv'
OUT = ROOT / 'site/src/assets/photos'
TS = ROOT / 'site/src/data/photos-v2.ts'
MAXSIDE = 1600

BANNED_SIGN = re.compile(r'savola|casablanca|rehlat|ashraqat|gadreen', re.I)
SECTION_CAT = [
    ('01-uniforms/0[1-4]', 'qahwajiin'), ('01-uniforms/0[5-8]', 'qahwajiyat'),
    ('02-men-services/01', 'qahwajiin'), ('02-men-services/02', 'qahwajiin'), ('02-men-services/03', 'rasmi'), ('02-men-services/04', 'buffet'),
    ('03-women-services', 'qahwajiyat'),
    ('04-offerings-food-drinks/0[1-3]', 'mashrubat'), ('04-offerings-food-drinks/0[4-5]', 'tumur'),
    ('04-offerings-food-drinks/06', 'shaabi'), ('04-offerings-food-drinks/07', 'buffet'), ('04-offerings-food-drinks/08', 'makatib'),
    ('04-offerings-food-drinks/09', 'kosha'),
    ('05-equipment-and-setups/0[12]', 'idda'), ('05-equipment-and-setups/03', 'shaabi'), ('05-equipment-and-setups/04', 'kosha'),
    ('05-equipment-and-setups/05', 'makatib'), ('05-equipment-and-setups/06', 'idda'),
    ('06-occasions-and-events/01', 'kosha'), ('06-occasions-and-events/02', 'rasmi'), ('06-occasions-and-events/03', 'makatib'),
    ('06-occasions-and-events/0[45]', 'rasmi'), ('06-occasions-and-events/06', 'shaabi'),
    ('07-partners-and-proof/02', 'tawthiq'), ('07-partners-and-proof/03', 'vip'),
]
SKIP_SECTIONS = ('07-partners-and-proof/00', '07-partners-and-proof/01')
PENALTY = {'watermark': .6, 'old_logo': .6, 'phone_bars': .4, 'text_overlay': .4, 'blur': .5, 'dark': .3,
           'competitor_frame': .5, 'stock': .2, 'ai_suspect': .2, 'duplicate': 0}

def cat_of(section):
    for pat, c in SECTION_CAT:
        if re.match(pat, section): return c
    return None

def dhash(im):
    g = im.convert('L').resize((9, 8), Image.LANCZOS); p = list(g.getdata())
    return sum(1 << i for i in range(64) if p[(i // 8) * 9 + i % 8] > p[(i // 8) * 9 + i % 8 + 1])

def trim_bars(im, thr=14):
    g = im.convert('L'); w, h = g.size; px = g.load()
    def dark_row(y): return sum(px[x, y] for x in range(0, w, max(1, w // 60))) / len(range(0, w, max(1, w // 60))) < thr
    def dark_col(x): return sum(px[x, y] for y in range(0, h, max(1, h // 60))) / len(range(0, h, max(1, h // 60))) < thr
    t = 0
    while t < h // 3 and dark_row(t): t += 1
    b = h - 1
    while b > h * 2 // 3 and dark_row(b): b -= 1
    l = 0
    while l < w // 3 and dark_col(l): l += 1
    r = w - 1
    while r > w * 2 // 3 and dark_col(r): r -= 1
    return im.crop((l, t, r + 1, b + 1)) if (t or l or b < h - 1 or r < w - 1) else im

# NAME_POLICY: لا تعرّف على الأشخاص من الوجوه — الأسماء فقط إذا أكدها اسم الملف (fabinho/benzema/kante/rajkovic).
VIP_OVERRIDE = {
    'manager-selfie-vip-celebrity-01': ('سيلفي لأبو محسن ببطاقة اعتماد كأس العالم للأندية مع أحد كبار ضيوف البطولة', 'مع كبار ضيوف كأس العالم للأندية'),
    'manager-selfie-ittihad-player-02': ('سيلفي لأبو محسن مع أحد نجوم نادي الاتحاد بقميص النادي', 'مع أحد نجوم نادي الاتحاد'),
    'manager-selfie-kaec-the-venue-rally': ('سيلفي لأبو محسن مع أحد أبطال الراليات في مدينة الملك عبدالله الاقتصادية', 'مع أبطال الراليات في مدينة الملك عبدالله الاقتصادية'),
}

def clean_alt(alt, cat):
    alt = re.sub(r'\s*\(?\s*يلزم تأكيد الاسم[^)]*\)?', '', alt)
    alt = re.sub(r'(مع )?(شخصية|ضيف) (عامة|مشهور|سعودية|فنية|إعلامية)[^،.]*', 'مع أحد ضيوف الفعالية', alt) if cat == 'vip' and 'يلزم' in alt else alt
    alt = alt.replace('غير مصرح بعرضها', '').replace('عز الشيوخ', 'ميقاف').replace('كيف الشيوخ', 'ميقاف')
    return re.sub(r'\s{2,}', ' ', alt).strip(' ،.')

def slug(path):
    s = Path(path).stem.lower()
    s = re.sub(r'^msg_\d+-', '', s); s = re.sub(r'[^a-z0-9-]+', '-', s).strip('-')
    return s[:80]

def main():
    rows = list(csv.DictReader(open(CSV, encoding='utf-8-sig')))
    site = [dhash(Image.open(p)) for p in OUT.glob('*.jpg') if not p.name.startswith('v2-')]
    best = {}
    for r in rows:
        if r['section'].startswith(SKIP_SECTIONS): continue
        f = SRC / r['path']
        if not f.exists(): continue
        h = hashlib.md5(f.read_bytes()).hexdigest()
        rank = {'yes': 2, 'review': 1, 'no': 0}[r['keep']]
        if h not in best or rank > best[h][0]: best[h] = (rank, r, f)
    out, skipped_site, banned, names = [], 0, [], set()
    for h, (rank, r, f) in best.items():
        if BANNED_SIGN.search(r['path']) or 'غير مصرح بعرضها' in r['alt']:
            banned.append(r['path']); continue
        cat = cat_of(r['section'])
        if not cat: continue
        im = ImageOps.exif_transpose(Image.open(f)).convert('RGB')
        if min(dhash(im) ^ s for s in site).bit_count() <= 10 if site else False:
            skipped_site += 1; continue
        issues = [i.strip() for i in r['issues'].split(',') if i.strip()]
        if cat in ('vip', 'tawthiq') or 'phone_bars' in issues: im = trim_bars(im)
        if cat in ('vip', 'tawthiq') or 'dark' in issues:
            im = ImageOps.autocontrast(im, cutoff=1, preserve_tone=True)
            im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=3))
        else:
            # تحسين خفيف وطبيعي لكل الصور (قرار المالك 2026-12-14: «حسّنها شي بسيط، أهم شي واقعي») — بلا ذكاء اصطناعي
            im = ImageOps.autocontrast(im, cutoff=0.4, preserve_tone=True)
            im = ImageEnhance.Color(im).enhance(1.04)
            im = im.filter(ImageFilter.UnsharpMask(radius=1.0, percent=40, threshold=3))
        w, hh = im.size
        if max(w, hh) > MAXSIDE:
            k = MAXSIDE / max(w, hh); im = im.resize((round(w * k), round(hh * k)), Image.LANCZOS); w, hh = im.size
        name = slug(r['path']); base = name; n = 2
        while name in names: name = f'{base}-{n}'; n += 1
        names.add(name)
        im.save(OUT / f'v2-{name}.jpg', 'JPEG', quality=88, optimize=True, progressive=True)
        score = float(r['score'] or 3) - sum(PENALTY.get(i, 0) for i in issues) + (.3 if r['hero_ok'] == 'yes' else 0) + (.1 * rank)
        orient = 'h' if w / hh > 1.15 else 'v' if hh / w > 1.15 else 's'
        focal = '50% 30%' if cat == 'vip' else '50% 40%' if orient == 'v' else '50% 50%'
        alt, title = VIP_OVERRIDE.get(slug(r['path']), (clean_alt(r['alt'], cat), r['title'].strip()))
        out.append(dict(key='w' + h[:6], name=name, cat=cat, title=title, alt=alt,
                        score=round(max(score, .5), 2), hero=(r['hero_ok'] == 'yes' and not issues and orient == 'h'),
                        orient=orient, focal=focal, section=r['section'], issues=issues))
    out.sort(key=lambda e: -e['score'])
    L = ['// مولَّد بـ tools/media/import_v2.py — صور حزمة v2 (الأجزاء 01–10) — لا تحرّر يدوياً', "import type { ImageMetadata } from 'astro';"]
    L += [f"import p_{e['key']} from '../assets/photos/v2-{e['name']}.jpg';" for e in out]
    L += ["export type V2Cat = 'qahwajiin'|'qahwajiyat'|'rasmi'|'kosha'|'makatib'|'shaabi'|'tumur'|'buffet'|'idda'|'taqm'|'mashrubat'|'tawthiq'|'vip';",
          "export type V2Photo = { src: ImageMetadata; alt: string; cat: V2Cat; title: string; focal: string; orient: 'h'|'v'|'s'; score: number; hero: boolean; place?: string; video?: boolean; flags?: readonly string[] };",
          'export const PHOTOS_V2 = {']
    esc = lambda s: s.replace('\\', '\\\\').replace("'", "\\'")
    for e in out:
        fl = f", flags: [{', '.join(repr(i) for i in e['issues'])}]" if e['issues'] else ''
        L.append(f"  {e['key']}: {{ src: p_{e['key']}, alt: '{esc(e['alt'])}', cat: '{e['cat']}', title: '{esc(e['title'])}', focal: '{e['focal']}', orient: '{e['orient']}', score: {e['score']}, hero: {str(e['hero']).lower()}{fl} }},")
    L.append('} as const satisfies Record<string, V2Photo>;')
    TS.write_text('\n'.join(L) + '\n', encoding='utf-8')
    from collections import Counter
    print(f'imported {len(out)} · skipped (already on site) {skipped_site} · banned-sign {len(banned)}')
    print(dict(Counter(e['cat'] for e in out)))
    print('banned:', banned)

if __name__ == '__main__':
    main()
