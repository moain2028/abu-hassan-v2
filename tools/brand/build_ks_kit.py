#!/usr/bin/env python3
"""كيف الشيوخ — brand kit from the approved emblem badge (generated, ADR-0014).

Input : assets/brand/source/emblem-badge-master.png  (the man pouring, inside an ivory disc + gold ring, on charcoal)
        assets/brand/source/lockup-medallion-dark-master.png  (badge + gold calligraphy «كيف الشيوخ», dark)
        assets/brand/source/lockup-medallion-ivory-master.png (badge + black calligraphy, light)
Output: assets/brand/export/*  (masters)  ·  site/public/brand/* + favicons + PWA icons + OG
Usage : python3 tools/brand/build_ks_kit.py
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

R = Path(__file__).resolve().parents[2]
SRC = R / 'assets/brand/source'; EXP = R / 'assets/brand/export'; PUB = R / 'site/public'
EXP.mkdir(parents=True, exist_ok=True); (PUB / 'brand').mkdir(parents=True, exist_ok=True); (PUB / 'og').mkdir(exist_ok=True)
INK = (15, 13, 11)

def disc(img: Image.Image) -> Image.Image:
    """Find the gold ring on the charcoal ground and cut the badge out as a perfect anti-aliased circle."""
    a = np.asarray(img.convert('RGB')).astype(int)
    ys, xs = np.where(a.sum(2) > 150)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    r = max(xs.max() - xs.min(), ys.max() - ys.min()) / 2 - 2
    S = 4; W, H = img.size
    m = Image.new('L', (W * S, H * S), 0)
    ImageDraw.Draw(m).ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), fill=255)
    out = img.convert('RGBA'); out.putalpha(m.resize((W, H), Image.LANCZOS))
    return out.crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r)))

def save_all(im: Image.Image, stem: str, sizes, fmts=('png', 'webp', 'avif')):
    for s in sizes:
        x = im.resize((s, s), Image.LANCZOS)
        for f in fmts:
            p = PUB / 'brand' / f'{stem}-{s}.{f}'
            if f == 'png': x.save(p, optimize=True)
            elif f == 'webp': x.save(p, 'WEBP', quality=88, method=6)
            else: x.save(p, 'AVIF', quality=62, speed=2)

badge = disc(Image.open(SRC / 'emblem-badge-master.png')).resize((1024, 1024), Image.LANCZOS)
badge.save(EXP / 'emblem-1024.png')
save_all(badge, 'emblem', (96, 128, 192, 256, 512))

# favicons / PWA: the badge reads at 32px as a gold coin with the white-thobe figure; maskable = badge on ink with safe zone
for s, name in ((16, 'favicon-16.png'), (32, 'favicon-32.png'), (180, 'apple-touch-icon.png'), (192, 'icon-192.png'), (512, 'icon-512.png')):
    bg = Image.new('RGBA', (s, s), INK + (255,)) if name.startswith(('apple', 'icon')) else Image.new('RGBA', (s, s), (0, 0, 0, 0))
    pad = round(s * (.06 if name.startswith(('apple', 'icon')) else 0))
    bg.alpha_composite(badge.resize((s - 2 * pad, s - 2 * pad), Image.LANCZOS), (pad, pad))
    bg.save(PUB / name, optimize=True)
m = Image.new('RGBA', (512, 512), INK + (255,)); m.alpha_composite(badge.resize((360, 360), Image.LANCZOS), (76, 76)); m.save(PUB / 'icon-maskable-512.png', optimize=True)
badge.resize((48, 48), Image.LANCZOS).save(PUB / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])

# full lockups (badge + calligraphy), trimmed
def trim(im, bg, pad=24):
    a = np.asarray(im.convert('RGB')).astype(int); d = np.abs(a - np.array(bg)).sum(2) > 40
    ys, xs = np.where(d); return im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(im.width, xs.max() + pad), min(im.height, ys.max() + pad)))
dark = Image.open(SRC / 'lockup-medallion-dark-master.png').convert('RGB')
lt = Image.open(SRC / 'lockup-medallion-ivory-master.png').convert('RGB')
dk = trim(dark, dark.getpixel((8, 8))); lk = trim(lt, lt.getpixel((8, 8)))
dk.save(EXP / 'lockup-stacked-dark.png'); lk.save(EXP / 'lockup-stacked-ivory.png')
for im, n in ((dk, 'lockup-dark'), (lk, 'lockup-ivory')):
    w = 640; x = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    x.save(PUB / 'brand' / f'{n}-640.webp', 'WEBP', quality=86, method=6); x.save(PUB / 'brand' / f'{n}-640.avif', 'AVIF', quality=60, speed=2)

# default OG 1200×630: lockup on ink with a soft gold glow
og = Image.new('RGB', (1200, 630), INK)
g = Image.new('L', (1200, 630), 0); ImageDraw.Draw(g).ellipse((300, -80, 900, 700), fill=90); g = g.filter(ImageFilter.GaussianBlur(120))
og.paste(Image.new('RGB', (1200, 630), (120, 92, 40)), (0, 0), g)
h = 560; x = dk.resize((round(dk.width * h / dk.height), h), Image.LANCZOS)
mask = Image.fromarray((np.abs(np.asarray(x).astype(int) - np.array(dark.getpixel((8, 8)))).sum(2) > 30).astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(.6))
og.paste(x, ((1200 - x.width) // 2, 35), mask)
og.save(PUB / 'og/og-default.jpg', quality=84, optimize=True, progressive=True)
print('ok', badge.size, dk.size, lk.size)
