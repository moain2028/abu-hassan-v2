#!/usr/bin/env python3
"""جرد ملفات العميل الأصلية ← docs/client/originals/MANIFEST.md

لكل ملف: النوع، الحجم، المدة (صوت/فيديو)، الأبعاد (صورة/فيديو)، تاريخ الإنشاء
المضمَّن إن وُجد، وبصمة SHA-256 تثبت أن الأصل لم يُعدَّل.

الاستخدام:  python3 tools/ingest/inventory.py [originals_dir]
"""
import hashlib, json, subprocess, sys, zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs/client/originals"
AUDIO = {".opus", ".ogg", ".m4a", ".mp3", ".wav", ".aac", ".amr", ".flac"}
VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".avi"}
IMAGE = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".heic", ".svg", ".avif"}
TEXT = {".txt", ".md", ".json", ".html", ".csv"}
DOC = {".pdf", ".docx", ".doc", ".pptx"}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(p: Path) -> dict:
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)],
            capture_output=True, text=True, timeout=60).stdout
        d = json.loads(out or "{}")
    except Exception:
        return {}
    fmt, info = d.get("format", {}), {}
    if "duration" in fmt:
        info["duration_s"] = round(float(fmt["duration"]), 1)
    tags = {k.lower(): v for k, v in (fmt.get("tags") or {}).items()}
    if "creation_time" in tags:
        info["created"] = tags["creation_time"]
    for s in d.get("streams", []):
        if s.get("codec_type") == "video" and s.get("width"):
            info["dims"] = f'{s["width"]}×{s["height"]}'
            info["vcodec"] = s.get("codec_name")
            if s.get("pix_fmt", "").startswith(("yuva", "argb", "rgba")):
                info["alpha"] = True
            if (s.get("tags") or {}).get("alpha_mode") == "1":
                info["alpha"] = True
        if s.get("codec_type") == "audio":
            info["acodec"] = s.get("codec_name")
    return info


def kind(p: Path) -> str:
    e = p.suffix.lower()
    return ("audio" if e in AUDIO else "video" if e in VIDEO else "image" if e in IMAGE
            else "text" if e in TEXT else "document" if e in DOC else "archive" if e == ".zip" else "other")


def human(n: int) -> str:
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.0f}{u}" if u == "B" else f"{n:.1f}{u}"
        n /= 1024
    return f"{n:.1f}TB"


def mmss(s):
    return "" if s is None else f"{int(s // 60)}:{int(s % 60):02d}"


def main():
    files = sorted(p for p in SRC.rglob("*") if p.is_file() and p.name not in {".gitkeep", "MANIFEST.md"})
    rows, totals = [], {}
    for p in files:
        k, info = kind(p), {}
        if k in {"audio", "video"}:
            info = probe(p)
        elif k == "image":
            try:
                from PIL import Image
                with Image.open(p) as im:
                    info["dims"] = f"{im.width}×{im.height}"
            except Exception:
                pass
        elif k == "archive":
            try:
                info["entries"] = len(zipfile.ZipFile(p).namelist())
            except Exception:
                pass
        totals.setdefault(k, [0, 0.0])
        totals[k][0] += 1
        totals[k][1] += info.get("duration_s", 0)
        rows.append((p.relative_to(SRC).as_posix(), k, p.stat().st_size, info, sha256(p)))

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    out = [f"# جرد الملفات الأصلية\n> مُولَّد آلياً بـ `tools/ingest/inventory.py` — {now}. **الأصول لا تُعدَّل أبداً**؛ البصمة تثبت ذلك.\n",
           "## الملخص", "| النوع | العدد | المدة الإجمالية |", "|---|---|---|"]
    for k, (n, dur) in sorted(totals.items()):
        out.append(f"| {k} | {n} | {mmss(dur) if dur else '—'} |")
    out += ["", "## الملفات", "| # | الملف | النوع | الحجم | المدة | الأبعاد | تفاصيل | SHA-256 |", "|---|---|---|---|---|---|---|---|"]
    for i, (rel, k, size, info, h) in enumerate(rows, 1):
        extra = " ".join(x for x in [info.get("vcodec") or "", info.get("acodec") or "",
                                     "شفافية✓" if info.get("alpha") else "",
                                     f'{info["entries"]} ملف' if "entries" in info else "",
                                     info.get("created", "")[:10]] if x)
        out.append(f"| {i} | `{rel}` | {k} | {human(size)} | {mmss(info.get('duration_s'))} | {info.get('dims', '')} | {extra} | `{h[:12]}` |")
    (SRC / "MANIFEST.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(rows)} files → {SRC / 'MANIFEST.md'}")
    for k, (n, dur) in sorted(totals.items()):
        print(f"  {k:9} {n:4}  {mmss(dur) if dur else ''}")


if __name__ == "__main__":
    main()
