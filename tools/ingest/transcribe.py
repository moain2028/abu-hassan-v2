#!/usr/bin/env python3
"""تفريغ كل التسجيلات الصوتية بثلاثة محرّكات مستقلة (ElevenLabs Scribe v2 + Whisper + Gemini) بالتوازي.

المخرجات (قابلة للاستئناف — يتخطى ما تم):
  docs/client/transcripts/raw/<engine>/<name>.json   الرد الخام لكل محرّك
  docs/client/transcripts/raw/uploads.json           رابط الرفع لكل ملف (كاش)

الاستخدام:  python3 tools/ingest/transcribe.py [audio_dir] [--workers 6]
"""
import argparse, json, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/client/transcripts/raw"
# value = pass the context prompt? Whisper echoes/hallucinates with a prompt ("شكرا على المشاهدة") — see LESSONS
ENGINES = {"elevenlabs_scribe_v2": True, "whisper-1": False, "gemini-3-flash-preview": True}
PROMPT = ("محادثة واتساب بين عميل سعودي من المنطقة الشرقية (أبو سعد، لهجة خليجية) ومطوّر مواقع يمني "
          "(م. معين العباسي، لهجة يمنية) عن موقع «طيف الضيافة» tayfaldiafa.com: قهوجيين، صبابين، مباشرين، "
          "قهوجيات، صبابات، دلة، فنجال، كيف الضيافة، حراج، الدمام، الخبر، الظهران، القطيف، الجبيل، الأحساء، "
          "واتساب، جوجل، سيو، دومين، شعار.")
lock = threading.Lock()


def gsk(*args, timeout=600):
    r = subprocess.run(["gsk", *args], capture_output=True, text=True, timeout=timeout)
    try:
        return json.loads(r.stdout)
    except Exception:
        raise RuntimeError((r.stdout + r.stderr)[:400])


def upload(path: Path, cache: dict) -> str:
    if path.name in cache:
        return cache[path.name]
    url = gsk("upload", str(path))["data"]["file_wrapper_url"]
    with lock:
        cache[path.name] = url
        (OUT / "uploads.json").write_text(json.dumps(cache, ensure_ascii=False, indent=1))
    return url


def job(path: Path, engine: str, cache: dict):
    dst = OUT / engine / f"{path.stem}.json"
    if dst.exists():
        return path.name, engine, "skip"
    for attempt in range(3):
        try:
            url = upload(path, cache)
            args = ["transcribe", "-i", url, "-m", engine] + (["--prompt", PROMPT] if ENGINES[engine] else [])
            res = gsk(*args)
            item = res["data"][url]
            if item.get("status") != "completed":
                raise RuntimeError(str(item)[:300])
            dst.write_text(json.dumps(item, ensure_ascii=False, indent=1))
            return path.name, engine, "ok"
        except Exception as e:  # retry transient failures
            err = str(e)
    return path.name, engine, f"FAIL {err[:200]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio_dir", nargs="?", default=str(ROOT / "docs/client/originals/01-whatsapp-client"))
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    files = sorted(Path(a.audio_dir).glob("*.opus"))
    for e in ENGINES:
        (OUT / e).mkdir(parents=True, exist_ok=True)
    cache_f = OUT / "uploads.json"
    cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
    jobs = [(f, e) for f in files for e in ENGINES]
    done = fail = 0
    with ThreadPoolExecutor(a.workers) as ex:
        for fut in as_completed([ex.submit(job, f, e, cache) for f, e in jobs]):
            name, eng, st = fut.result()
            done += 1
            if st.startswith("FAIL"):
                fail += 1
                print(f"  ✘ {name} [{eng}] {st}", flush=True)
            if done % 20 == 0 or done == len(jobs):
                print(f"{done}/{len(jobs)} done, {fail} failed", flush=True)
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
