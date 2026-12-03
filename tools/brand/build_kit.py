#!/usr/bin/env python3
"""Build the Tayf Al-Diafa brand kit from the approved masters.

Inputs  (assets/brand/source, assets/brand/vector):
  seal-3d-master.png            photoreal copper seal, RGBA 1536²
  wordmark-thuluth-trace.svg    potrace vector of the Thuluth wordmark (diacritics removed)
Outputs:
  assets/brand/export/*         print/social exports (PNG)
  site/public/brand/*           web assets (SVG, WebP, AVIF, favicons)
Run:  python3 tools/brand/build_kit.py
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "assets/brand/source"
VEC = ROOT / "assets/brand/vector"
EXP = ROOT / "assets/brand/export"
WEB = ROOT / "site/public/brand"
PUB = ROOT / "site/public"
for d in (EXP, WEB):
    d.mkdir(parents=True, exist_ok=True)

INK = (26, 10, 16)
WINE = (58, 16, 27)
IVORY = (245, 239, 230)

# ---------------------------------------------------------------- wordmark SVGs
wm_raw = (VEC / "wordmark-thuluth-trace.svg").read_text()
vb = re.search(r'viewBox="([^"]+)"', wm_raw).group(1)
paths = "".join(re.findall(r"<path[^>]*/>", wm_raw))
paths = re.sub(r'\sfill="[^"]*"', "", paths)

COPPER_GRAD = (
    '<linearGradient id="tc" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#fbe7c6"/><stop offset=".38" stop-color="#e2b183"/>'
    '<stop offset=".62" stop-color="#b9804f"/><stop offset="1" stop-color="#7a4628"/>'
    "</linearGradient>"
)


def wordmark(fill: str, grad: bool = False, title: bool = True) -> str:
    t = "<title>طيف الضيافة</title>" if title else ""
    defs = f"<defs>{COPPER_GRAD}</defs>" if grad else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="طيف الضيافة">'
        f'{t}{defs}<g fill="{fill}">{paths}</g></svg>'
    )


(WEB / "wordmark-copper.svg").write_text(wordmark("url(#tc)", grad=True))
(WEB / "wordmark-ivory.svg").write_text(wordmark("#f5efe6"))
(WEB / "wordmark-ink.svg").write_text(wordmark("#1a0a10"))
(WEB / "wordmark-current.svg").write_text(wordmark("currentColor"))
# raw path data for inline use in Astro components
(ROOT / "site/src/components/brand").mkdir(parents=True, exist_ok=True)
(ROOT / "site/src/components/brand/wordmark-paths.txt").write_text(f"{vb}\n{paths}\n")

# ---------------------------------------------------------------- seal rasters
seal = Image.open(SRC / "seal-3d-master.png").convert("RGBA")
bbox = seal.getchannel("A").point(lambda a: 255 if a > 24 else 0).getbbox()
seal = seal.crop(bbox)
side = max(seal.size)
sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
sq.paste(seal, ((side - seal.width) // 2, (side - seal.height) // 2), seal)
seal = sq


def save_web(img: Image.Image, stem: str, size: int, q: int = 82) -> None:
    im = img.resize((size, size), Image.LANCZOS)
    im.save(WEB / f"{stem}-{size}.webp", "WEBP", quality=q, method=6)
    im.save(WEB / f"{stem}-{size}.avif", "AVIF", quality=q - 22, speed=2)
    if size <= 256:
        im.save(WEB / f"{stem}-{size}.png", optimize=True)


for s in (96, 160, 256, 384, 640, 1024):
    save_web(seal, "seal", s)
seal.resize((1400, 1400), Image.LANCZOS).save(EXP / "seal-3d-1400.png", optimize=True)

# ---------------------------------------------------------------- favicons
# small sizes: the seal is too detailed below 48px -> crop the inner medallion
inner = seal.crop((int(side * 0.14), int(side * 0.14), int(side * 0.86), int(side * 0.86)))
circle = Image.new("L", inner.size, 0)
ImageDraw.Draw(circle).ellipse((0, 0, inner.width - 1, inner.height - 1), fill=255)
inner_r = Image.new("RGBA", inner.size, (0, 0, 0, 0))
inner_r.paste(inner, (0, 0), circle)


def fav(img: Image.Image, size: int, sharpen: bool = True) -> Image.Image:
    im = img.resize((size, size), Image.LANCZOS)
    if sharpen and size <= 64:
        im = im.filter(ImageFilter.UnsharpMask(radius=0.6, percent=140, threshold=1))
    return im


fav(inner_r, 32).save(PUB / "favicon-32.png", optimize=True)
fav(inner_r, 16).save(PUB / "favicon-16.png", optimize=True)
fav(inner_r, 48).save(
    PUB / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)]
)

# apple-touch & PWA: seal centred on wine ground (no transparency allowed on iOS)
def on_ground(size: int, pad: float, color=WINE) -> Image.Image:
    bg = Image.new("RGBA", (size, size), color + (255,))
    inner_size = int(size * (1 - 2 * pad))
    s = seal.resize((inner_size, inner_size), Image.LANCZOS)
    bg.paste(s, ((size - inner_size) // 2,) * 2, s)
    return bg


on_ground(180, 0.06).convert("RGB").save(PUB / "apple-touch-icon.png", optimize=True)
on_ground(192, 0.04).save(PUB / "icon-192.png", optimize=True)
on_ground(512, 0.04).save(PUB / "icon-512.png", optimize=True)
on_ground(512, 0.14).save(PUB / "icon-maskable-512.png", optimize=True)

# SVG favicon: embed the 64px inner medallion as WebP data (crisp, tiny, scalable container)
import base64, io

buf = io.BytesIO()
fav(inner_r, 64).save(buf, "WEBP", quality=88, method=6)
b64 = base64.b64encode(buf.getvalue()).decode()
(PUB / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    f'<image width="64" height="64" href="data:image/webp;base64,{b64}"/></svg>'
)

# ---------------------------------------------------------------- lockup exports
def render_svg(svg_text: str, width: int) -> Image.Image:
    p = subprocess.run(
        ["rsvg-convert", "-w", str(width), "-f", "png"],
        input=svg_text.encode(), capture_output=True, check=True,
    )
    return Image.open(io.BytesIO(p.stdout)).convert("RGBA")


def lockup_h(bg, wm_svg: str, w=2400, h=900) -> Image.Image:
    canvas = Image.new("RGBA", (w, h), bg)
    sh = int(h * 0.80)
    s = seal.resize((sh, sh), Image.LANCZOS)
    wm = render_svg(wm_svg, int(w * 0.52))
    gap = int(h * 0.08)
    total = sh + gap + wm.width
    x0 = (w - total) // 2
    # RTL reading: seal on the right, wordmark on the left
    canvas.paste(s, (x0 + wm.width + gap, (h - sh) // 2), s)
    canvas.paste(wm, (x0, (h - wm.height) // 2), wm)
    return canvas


def lockup_v(bg, wm_svg: str, w=1600, h=2000) -> Image.Image:
    canvas = Image.new("RGBA", (w, h), bg)
    sh = int(w * 0.62)
    s = seal.resize((sh, sh), Image.LANCZOS)
    wm = render_svg(wm_svg, int(w * 0.78))
    y = (h - (sh + 60 + wm.height)) // 2
    canvas.paste(s, ((w - sh) // 2, y), s)
    canvas.paste(wm, ((w - wm.width) // 2, y + sh + 60), wm)
    return canvas


cop = wordmark("url(#tc)", grad=True)
lockup_h(INK + (255,), cop).convert("RGB").save(EXP / "lockup-horizontal-ink.png", optimize=True)
lockup_h(IVORY + (255,), wordmark("#3a101b")).convert("RGB").save(EXP / "lockup-horizontal-ivory.png", optimize=True)
lockup_h((0, 0, 0, 0), cop).save(EXP / "lockup-horizontal-transparent.png", optimize=True)
lockup_v(INK + (255,), cop).convert("RGB").save(EXP / "lockup-stacked-ink.png", optimize=True)
lockup_v((0, 0, 0, 0), cop).save(EXP / "lockup-stacked-transparent.png", optimize=True)
# profile picture for WhatsApp / Instagram / Google Business (square, wine ground)
on_ground(1080, 0.07).convert("RGB").save(EXP / "profile-1080.jpg", quality=92)

print("brand kit built:")
for d in (WEB, EXP):
    for f in sorted(d.iterdir()):
        print(f"  {f.relative_to(ROOT)}  {f.stat().st_size:,} B")
for f in ("favicon.ico", "favicon.svg", "favicon-32.png", "apple-touch-icon.png", "icon-512.png"):
    print(f"  site/public/{f}  {(PUB / f).stat().st_size:,} B")
