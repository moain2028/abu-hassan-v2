#!/usr/bin/env bash
# Re-encode the dallah alpha clip for smooth playback on every phone.
# Stacked alpha (premultiplied colour on top, alpha mask below) composited by src/scripts/alpha-video.ts (WebGL),
# technique: https://jakearchibald.com/2024/video-with-transparency/
# Decoder-friendly choices (stutter fixes):
#   • frame padded 440×632 → 448×640 (transparent) so every dimension is a multiple of 16 — some Android hardware
#     decoders refuse odd macroblock sizes and fall back to slow software decoding;
#   • H.264 Main profile, level 3.0, 2 B-frames, keyframe every 24 frames (1 s) — universally hardware-decoded,
#     cheap loop/seek; the clip loops seamlessly (last→first frame diff < a normal frame step).
set -euo pipefail
SRC=${1:-assets/video/dallah-pour-alpha.webm}
OUT=site/public/video
TMP=$(mktemp -d)
ffmpeg -v error -y -c:v libvpx-vp9 -i "$SRC" -vf "pad=448:640:4:4:color=black@0,format=rgba" -pix_fmt rgba -f rawvideo -an "$TMP/rgba.raw"
ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 448x640 -r 24 -i "$TMP/rgba.raw" \
  -filter_complex "[0:v]format=rgba,split[a][b];[a]premultiply=inplace=1,format=rgb24[c];[b]alphaextract,format=gray,format=rgb24[m];[c][m]vstack,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -preset veryslow -crf 31 -tune film -profile:v main -level 3.0 -bf 2 -g 24 -keyint_min 24 -sc_threshold 0 \
  -movflags +faststart -an "$OUT/dallah-pour.mp4"
ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 448x640 -i "$TMP/rgba.raw" -frames:v 1 "$TMP/poster.png"
python3 -c "
from PIL import Image
im=Image.open('$TMP/poster.png')
im.save('$OUT/dallah-poster.webp','WEBP',quality=80,method=6)
im.save('$OUT/dallah-poster.avif','AVIF',quality=60,speed=2)"
rm -rf "$TMP"; ls -la "$OUT"
