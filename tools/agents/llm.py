#!/usr/bin/env python3
"""استدعاء نموذج مباشر عبر بروكسي Genspark بالبث (streaming) — للتقارير الطويلة.

لماذا: الوكيل (opencode) يحاول كتابة التقرير كاملاً في استدعاء Write واحد، والبروكسي يقطع
أي بث يصمت 180 ثانية (upstream idle timeout). البث المباشر يكتب كل جزء فور وصوله إلى الملف.

الاستخدام:
  python3 tools/agents/llm.py -m claude-opus-5 -t task.md -o out.md [-c ctx1.md ctx2.md ...]
    -t  ملف المهمة (التعليمات)      -c  ملفات سياق تُرفق كاملة قبل المهمة
    -o  ملف المخرَج (يُكتب تدريجياً)  --max  حد التوكنات (افتراضي 32000)
"""
import argparse, json, os, sys, time, urllib.request
from pathlib import Path


def cfg():
    # بيئة GenTeam: OPENAI_BASE_URL + GSK_API_KEY؛ وإلا ملف ~/.genspark_llm.yaml (بيئة طيف)
    key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GSK_API_KEY")
    if os.environ.get("OPENAI_BASE_URL") and key:
        return os.environ["OPENAI_BASE_URL"], key
    import yaml
    c = yaml.safe_load(open(os.path.expanduser("~/.genspark_llm.yaml")))["openai"]
    return os.environ.get("OPENAI_BASE_URL", c["base_url"]), os.environ.get("OPENAI_API_KEY", c["api_key"])


def stream(model, messages, out: Path, max_tokens=32000, retries=3):
    base, key = cfg()
    body = json.dumps({"model": model, "max_tokens": max_tokens, "stream": True, "messages": messages}).encode()
    for attempt in range(1, retries + 1):
        out.write_text("", encoding="utf-8")
        n, t0 = 0, time.time()
        try:
            req = urllib.request.Request(f"{base}/chat/completions", data=body, method="POST",
                                         headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=900) as r, out.open("a", encoding="utf-8") as f:
                for raw in r:
                    line = raw.decode("utf-8", "ignore").strip()
                    if not line.startswith("data:") or line == "data: [DONE]":
                        continue
                    try:
                        ch = json.loads(line[5:])
                    except json.JSONDecodeError:
                        continue
                    for c in ch.get("choices", []):
                        piece = (c.get("delta") or {}).get("content") or ""
                        if piece:
                            f.write(piece); f.flush(); n += len(piece)
                        if c.get("finish_reason") == "length":
                            print(f"  ⚠ {out.name}: stopped at max_tokens", file=sys.stderr)
            if n > 200:
                print(f"  ✔ {out.name}: {n} chars in {int(time.time()-t0)}s (attempt {attempt})")
                return True
            raise RuntimeError(f"empty output ({n} chars)")
        except Exception as e:  # noqa: BLE001
            print(f"  ✘ {out.name} attempt {attempt}: {str(e)[:200]}", file=sys.stderr)
            time.sleep(5 * attempt)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-m", "--model", default="claude-opus-5")
    ap.add_argument("-t", "--task", required=True)
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("-c", "--context", nargs="*", default=[])
    ap.add_argument("--max", type=int, default=32000)
    a = ap.parse_args()
    ctx = "".join(f"\n\n<file path=\"{p}\">\n{Path(p).read_text(encoding='utf-8')}\n</file>" for p in a.context)
    task = Path(a.task).read_text(encoding="utf-8")
    msgs = [{"role": "system", "content": "أنت فريق استشاري من الطراز الأول (محلل أعمال، مدير مشروع، مدير إبداعي، مهندس). "
                                          "تكتب بالعربية بدقة ومهنية. تُخرج الوثيقة المطلوبة فقط بصيغة Markdown، بلا مقدمات أو تعليقات خارجها."},
            {"role": "user", "content": f"# الملفات المرفقة{ctx}\n\n# المهمة\n{task}"}]
    sys.exit(0 if stream(a.model, msgs, Path(a.out), a.max) else 1)


if __name__ == "__main__":
    main()
