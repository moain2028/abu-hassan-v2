#!/usr/bin/env python3
"""Web assets from the approved header emblem (assets/brand/source/emblem-approved-cut.png)."""
from pathlib import Path
from PIL import Image, ImageFilter
import io, base64
ROOT = Path(__file__).resolve().parents[2]
src = Image.open(ROOT / 'assets/brand/source/emblem-approved-cut.png').convert('RGBA')
WEB = ROOT / 'site/public/brand'; PUB = ROOT / 'site/public'; WEB.mkdir(parents=True, exist_ok=True)
def rs(n, sharp=False):
    im = src.resize((n, n), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(.6, 120, 1)) if sharp else im
for n in (96, 128, 192, 256, 512):
    im = rs(n, n <= 128)
    im.save(WEB / f'emblem-{n}.webp', 'WEBP', quality=88, method=6)
    im.save(WEB / f'emblem-{n}.avif', 'AVIF', quality=70, speed=2)
    if n <= 192: im.save(WEB / f'emblem-{n}.png', optimize=True)
rs(32, True).save(PUB / 'favicon-32.png'); rs(16, True).save(PUB / 'favicon-16.png')
rs(48, True).save(PUB / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
buf = io.BytesIO(); rs(64, True).save(buf, 'WEBP', quality=90)
(PUB / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><image width="64" height="64" href="data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode() + '"/></svg>')
def ground(n, pad):
    bg = Image.new('RGBA', (n, n), (15, 12, 14, 255)); k = int(n * (1 - 2 * pad)); e = rs(k)
    bg.paste(e, ((n - k) // 2,) * 2, e); return bg
ground(180, .05).convert('RGB').save(PUB / 'apple-touch-icon.png', optimize=True)
ground(192, .03).save(PUB / 'icon-192.png', optimize=True)
ground(512, .03).save(PUB / 'icon-512.png', optimize=True)
ground(512, .13).save(PUB / 'icon-maskable-512.png', optimize=True)
print('emblem assets ok')
