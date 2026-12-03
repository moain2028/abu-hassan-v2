#!/usr/bin/env python3
"""مصالحة التفريغ: لكل تسجيل، نموذج قوي يقرأ نصوص المحرّكات الثلاثة + سياق المحادثة
ويُخرج نصاً واحداً موثوقاً — يختار فقط بين ما سمعته المحرّكات، ولا يخترع.

المخرجات: docs/client/transcripts/review/<name>.md   (يقرؤها merge.py تلقائياً)
          docs/client/transcripts/review/_report.json  ثقة كل تسجيل + الكلمات غير المحسومة

الاستخدام:  python3 tools/ingest/reconcile.py [--model claude-opus-5] [--workers 6] [--force]
"""
import argparse, json, os, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import merge  # noqa: E402  (parse_log, paths)

ROOT = merge.ROOT
REVIEW = merge.REVIEW
VOICE = ROOT / "docs/client/transcripts/voice-notes.json"

SYSTEM = """أنت مدقّق تفريغ صوتي محترف للهجات الخليجية (السعودية — المنطقة الشرقية) واليمنية.
تصلك ثلاث قراءات آلية مستقلة لنفس التسجيل الصوتي (Scribe بتوقيت، Whisper، Gemini) + سياق المحادثة قبله وبعده.
مهمتك: إنتاج أدق نص لما قيل فعلاً.

قواعد صارمة:
1. لا تخترع. كل كلمة في نصك يجب أن تكون مسموعة في قراءة واحدة على الأقل، أو تصحيحاً إملائياً واضحاً لها يؤيده السياق
   (مثال: «أبو سعيد» ← «أبو سعد» لأن العميل اسمه أبو سعد؛ «كيف الضيافة» اسم موقع منافس/مرجع).
2. حافظ على اللهجة كما قيلت (أبغى، وش، حق، يا غالي، با، نشتي…). لا تحوّلها للفصحى. لا تلخّص. لا تحذف التكرار ذا المعنى.
3. عند تعارض لا يحسمه السياق: اكتب القراءة الأرجح ثم [؟ بديل: …]. ما لم يُفهم إطلاقاً: [غير واضح].
4. أسماء وأرقام وأماكن (أحياء/مدن الشرقية، أرقام جوال، مبالغ، تواريخ، أسماء مواقع): دقّق فيها بعناية قصوى؛ إن اختلفت القراءات فاذكر الاحتمالات.
5. قسّم النص إلى فقرات قصيرة بحسب الأفكار.

أعد JSON فقط بهذا الشكل:
{"text": "<النص المصالَح>", "confidence": "high|medium|low", "uncertain": ["<كلمة/عبارة غير محسومة>: <الاحتمالات>"], "note": "<ملاحظة قصيرة للمحلل إن وُجد شيء مهم: قرار، رقم، طلب، تناقض — أو فارغ>"}"""


def cfg():
    import yaml
    c = yaml.safe_load(open(os.path.expanduser("~/.genspark_llm.yaml")))["openai"]
    return os.environ.get("OPENAI_BASE_URL", c["base_url"]), os.environ.get("OPENAI_API_KEY", c["api_key"])


def chat(model, system, user, max_tokens=6000):
    base, key = cfg()
    body = json.dumps({"model": model, "max_tokens": max_tokens, "temperature": 0,
                       "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}).encode()
    req = urllib.request.Request(f"{base}/chat/completions", data=body, method="POST",
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def context_for(msgs, name, before=8, after=4):
    i = next(k for k, m in enumerate(msgs) if m.get("voice") == name or f"{name}.opus" in m["text"])
    def fmt(m):
        return f"[{m['ts']}] {m['sender']}: {m['text'][:400]}"
    return "\n".join(fmt(m) for m in msgs[max(0, i - before):i]), "\n".join(fmt(m) for m in msgs[i + 1:i + 1 + after])


def one(v, msgs, model, force):
    name = v["file"][:-5]
    out = REVIEW / f"{name}.md"
    if out.exists() and not force:
        return name, "skip", None
    before, after = context_for(msgs, name)
    user = (f"المتحدث: {v['sender']} · الوقت: {v['ts']} · المدة: {v['duration_s']} ث · التسجيل #{v['n']}\n\n"
            f"### سياق قبل التسجيل\n{before}\n\n### سياق بعد التسجيل\n{after}\n\n"
            f"### قراءة Scribe (بتوقيت)\n" + "\n".join(v["scribe_segments"]) +
            f"\n\n### قراءة Whisper\n{v['whisper']}\n\n### قراءة Gemini\n{v['gemini']}\n")
    for attempt in range(3):
        try:
            raw = chat(model, SYSTEM, user)
            js = json.loads(re.search(r"\{.*\}", raw, re.S).group(0))
            break
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(3 * (attempt + 1))
    else:
        return name, f"FAIL {err}", None
    text = js.get("text", "").strip()
    meta = []
    if js.get("uncertain"):
        meta.append("**غير محسوم:** " + " · ".join(js["uncertain"]))
    if js.get("note"):
        meta.append("**ملاحظة للمحلل:** " + js["note"])
    out.write_text(text + ("\n\n" + "\n\n".join(meta) if meta else "") + "\n", encoding="utf-8")
    return name, "ok", {"n": v["n"], "confidence": js.get("confidence"), "uncertain": js.get("uncertain", []),
                        "note": js.get("note", ""), "agreement": v["agreement"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="claude-opus-5")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", nargs="*", help="أرقام تسجيلات محددة (#n)")
    a = ap.parse_args()
    REVIEW.mkdir(parents=True, exist_ok=True)
    msgs = merge.parse_log()
    notes = json.loads(VOICE.read_text())
    if a.only:
        notes = [v for v in notes if str(v["n"]) in a.only]
    rep_f = REVIEW / "_report.json"
    report = json.loads(rep_f.read_text()) if rep_f.exists() else {}
    done = fail = 0
    with ThreadPoolExecutor(a.workers) as ex:
        for fut in as_completed([ex.submit(one, v, msgs, a.model, a.force) for v in notes]):
            name, st, info = fut.result()
            done += 1
            if info:
                report[name] = info
            if st.startswith("FAIL"):
                fail += 1
                print(f"  ✘ {name} {st[:200]}", flush=True)
            if done % 10 == 0 or done == len(notes):
                print(f"{done}/{len(notes)} ({fail} failed)", flush=True)
                rep_f.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    rep_f.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
