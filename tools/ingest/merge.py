#!/usr/bin/env python3
"""دمج سجل واتساب + تفريغ المحرّكين في وثيقة زمنية واحدة، مع درجة توافق لكل تسجيل.

المخرجات:
  docs/client/transcripts/voice-notes.md          كل تسجيل: المرسل، الوقت، المدة، نص المحرّكين، التوافق
  docs/client/transcripts/conversation-unified.md المحادثة كاملة بالترتيب، والصوت مدمج في مكانه
  docs/client/transcripts/voice-notes.json        نفس البيانات بصيغة آلية (للوكلاء)
"""
import difflib, json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "docs/client/originals/01-whatsapp-client"
RAW = ROOT / "docs/client/transcripts/raw"
OUT = ROOT / "docs/client/transcripts"
LOG = SRC / "سجل الدردشة النصي.txt"
REVIEW = OUT / "review"            # تصحيحات بعد إعادة الاستماع: review/<name>.md (اختياري)
NAMES = {"مندوب الشرقية ابو اسعد طيف الضيافة": "أبو سعد (العميل)", "م.معين العباسي": "م. معين"}
AR_DIG = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
LINE = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})، (\d{1,2}):(\d{2}) ([صم]) - (.*)$")
THRESH = 0.55                       # تحت هذا التوافق: يُعلَّم للمراجعة


def clean(s):
    return s.replace("\u200f", "").replace("\u200e", "").replace("\u202a", "").replace("\u202c", "")


def parse_log():
    msgs = []
    for raw in LOG.read_text(encoding="utf-8").splitlines():
        line = clean(raw).translate(AR_DIG)
        m = LINE.match(line)
        if m:
            d, mo, y, h, mi, ap, rest = m.groups()
            h = int(h) % 12 + (12 if ap == "م" else 0)
            sender, _, text = rest.partition(": ")
            if not _:
                sender, text = "النظام", rest
            msgs.append({"ts": f"{y}-{int(mo):02d}-{int(d):02d} {h:02d}:{mi}", "sender": NAMES.get(sender, sender), "text": text})
        elif msgs:
            msgs[-1]["text"] += "\n" + clean(raw)
    return msgs


def norm(t):
    t = re.sub(r"[\u064B-\u0652\u0640]", "", t)            # تشكيل وتطويل
    t = re.sub(r"[إأآا]", "ا", t).replace("ة", "ه").replace("ى", "ي")
    return re.sub(r"[^\w\s]", " ", t).split()


def segs(item):
    s = item.get("segments") or ""
    return [l for l in s.splitlines() if l.strip()] if isinstance(s, str) else []


def seg_text(lines):
    return " ".join(l.split(": ", 1)[1] if ": " in l else l for l in lines).strip()


def duration(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True).stdout.strip()
    return round(float(out or 0), 1)


def mmss(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"


def main():
    msgs = parse_log()
    notes, idx = {}, 0
    for m in msgs:
        f = re.search(r"(PTT-\d{8}-WA\d{4})\.opus", m["text"])
        if not f:
            continue
        idx += 1
        name = f.group(1)
        sc = json.loads((RAW / "elevenlabs_scribe_v2" / f"{name}.json").read_text())
        wh = json.loads((RAW / "whisper-1" / f"{name}.json").read_text())
        gm = json.loads((RAW / "gemini-3-flash-preview" / f"{name}.json").read_text())
        st, wt, gt = seg_text(segs(sc)), seg_text(segs(wh)), (gm.get("full_text") or "").strip()
        sim = lambda a, b: difflib.SequenceMatcher(None, norm(a), norm(b)).ratio() if a and b else 0.0
        a_w, a_g = sim(st, wt), sim(st, gt)
        agree = max(a_w, a_g)          # Scribe مؤكَّد إن وافقه أي محرّك مستقل
        rev = REVIEW / f"{name}.md"
        notes[name] = {"n": idx, "file": f"{name}.opus", "sender": m["sender"], "ts": m["ts"],
                       "duration_s": duration(SRC / f"{name}.opus"), "scribe_segments": segs(sc),
                       "scribe": st, "whisper": wt, "gemini": gt, "agree_whisper": round(a_w, 2),
                       "agree_gemini": round(a_g, 2), "agreement": round(agree, 2),
                       "review": rev.read_text(encoding="utf-8").strip() if rev.exists() else None}
        m["voice"] = name

    (OUT / "voice-notes.json").write_text(json.dumps(list(notes.values()), ensure_ascii=False, indent=1), encoding="utf-8")

    low = [v for v in notes.values() if v["agreement"] < THRESH]
    tot = sum(v["duration_s"] for v in notes.values())
    by = {}
    for v in notes.values():
        by.setdefault(v["sender"], [0, 0.0])
        by[v["sender"]][0] += 1
        by[v["sender"]][1] += v["duration_s"]

    hdr = ["# التسجيلات الصوتية — تفريغ بثلاثة محرّكات", "",
           "> مُولَّد بـ `tools/ingest/merge.py`. المصدر الأساسي **ElevenLabs Scribe v2** (أدق في الاختبار على اللهجة الخليجية) "
           "ويُقارَن بمحرّكين مستقلين **Whisper** و **Gemini**. **التوافق** = أعلى تشابه كلمات بين Scribe وأحدهما بعد التطبيع؛ ما دون "
           f"{int(THRESH*100)}% يُعلَّم ⚠ ويُراجَع بإعادة الاستماع (التصحيح في `review/`).", "",
           f"**{len(notes)} تسجيلاً · {mmss(tot)} دقيقة** — " + " · ".join(f"{k}: {n} ({mmss(d)})" for k, (n, d) in by.items()),
           f" · **⚠ للمراجعة: {len(low)}**", ""]
    body = []
    for v in notes.values():
        flag = " ⚠" if v["agreement"] < THRESH else ""
        body += [f"## #{v['n']} · {v['sender']} · {v['ts']} · {mmss(v['duration_s'])} · توافق {int(v['agreement']*100)}%{flag}",
                 f"`{v['file']}`", ""]
        if v["review"]:
            body += ["**✔ بعد المراجعة:**", "", v["review"], ""]
        body += ["**Scribe (بتوقيت):**", ""] + [f"- {l}" for l in v["scribe_segments"]] + [""]
        body += [f"<details><summary>Whisper ({int(v['agree_whisper']*100)}%) · Gemini ({int(v['agree_gemini']*100)}%)</summary>", "",
                 "**Whisper:** " + (v["whisper"] or "_(فارغ)_"), "", "**Gemini:** " + (v["gemini"] or "_(فارغ)_"), "", "</details>", ""]
    (OUT / "voice-notes.md").write_text("\n".join(hdr + body) + "\n", encoding="utf-8")

    conv = ["# المحادثة الموحّدة — العميل أبو سعد ↔ م. معين (15–28 نوفمبر 2026)", "",
            "> نص واتساب الأصلي حرفياً + كل تسجيل صوتي مفرَّغ في مكانه الزمني. 🎙 = تسجيل صوتي (النص من Scribe، أو المراجَع إن وُجد). "
            "📎 = مرفق. ⚠ = توافق منخفض بين المحرّكين — راجع `voice-notes.md`.", ""]
    day = None
    for m in msgs:
        d = m["ts"][:10]
        if d != day:
            day = d
            conv += ["", f"## {d}", ""]
        t = m["ts"][11:]
        if "voice" in m:
            v = notes[m["voice"]]
            flag = " ⚠" if v["agreement"] < THRESH else ""
            text = v["review"] or v["scribe"] or "_(لا كلام)_"
            conv.append(f"**{t} · {m['sender']}** 🎙 #{v['n']} ({mmss(v['duration_s'])}){flag}: {text}")
        else:
            text = re.sub(r"(\S+\.(?:jpg|pdf|mp4|vcf)) \(الملف مرفق\)", r"📎 `\1`", m["text"]).strip() or "_(ملصق/رسالة فارغة)_"
            conv.append(f"**{t} · {m['sender']}:** {text}")
        conv.append("")
    (OUT / "conversation-unified.md").write_text("\n".join(conv) + "\n", encoding="utf-8")
    print(f"{len(msgs)} messages · {len(notes)} voice notes · {mmss(tot)} · low-agreement: {len(low)}")
    print("lowest:", ", ".join(f"#{v['n']}({int(v['agreement']*100)}%)" for v in sorted(low, key=lambda x: x["agreement"])[:30]))


if __name__ == "__main__":
    main()
