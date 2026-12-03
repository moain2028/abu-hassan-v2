#!/usr/bin/env python3
"""Pre-render the desert relief texture for the coverage map.

Replaces a live SVG feTurbulence+feDiffuseLighting filter (re-rasterised on
every repaint, costly on phones) with a static ~20 KB WebP. Fractal value
noise -> hillshade lit from the north-west -> fill colour baked in (opaque, no live blend). Output matches KSA_VIEW (400x330.1) at 0.8x (soft texture, scaled smoothly).
Usage: python3 tools/map/build_relief.py
"""
import numpy as np
from PIL import Image

W, H = 320, 264
rng = np.random.default_rng(7)

def octave(cells):
    g = rng.random((cells + 1, int(cells * H / W) + 2))
    img = Image.fromarray((g * 255).astype(np.uint8).T, 'L').resize((W, H), Image.BICUBIC)
    return np.asarray(img, dtype=np.float32) / 255

z = sum(octave(c) * a for c, a in [(10, 1), (22, .5), (48, .22)])
# dune ridges: stretched, angled ripples typical of the Rub' al Khali / Dahna
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
z += .18 * np.sin((xx * .6 + yy * .8) / 5.5 + octave(6) * 6)
gy, gx = np.gradient(z * 26)
az, el = np.radians(315), np.radians(45)
shade = np.sin(el) + np.cos(el) * (np.cos(az) * -gx + np.sin(az) * gy)
shade = shade / np.sqrt(1 + gx**2 + gy**2)
s = np.clip((shade - shade.mean()) / (3 * shade.std()), -1, 1)
# Bake the composite offline: map fill gradient (#2a1a21 -> #1a1216, same
# diagonal as <linearGradient id="ksa-fill">) soft-lit by the hillshade at 50%.
# Result is an opaque RGB image drawn plainly in the SVG (clip-path only):
# no live mix-blend-mode, so animations around it never force a re-blend.
g = np.clip(.5 + s * .43, 0, 1)[..., None]
t = ((xx / W + yy / H) / 2)[..., None]
c0 = np.array([0x2a, 0x1a, 0x21], np.float32) / 255
c1 = np.array([0x1a, 0x12, 0x16], np.float32) / 255
b = c0 + (c1 - c0) * t
d = np.where(b <= .25, ((16 * b - 12) * b + 4) * b, np.sqrt(b))
soft = np.where(g <= .5, b - (1 - 2 * g) * b * (1 - b), b + (2 * g - 1) * (d - b))
out = b + (soft - b) * .5
Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), 'RGB').save('site/public/map/relief.webp', 'WEBP', quality=60, method=6)
print('ok')
