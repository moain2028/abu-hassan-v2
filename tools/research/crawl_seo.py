#!/usr/bin/env python3
"""زحف SEO لكل صفحات خريطة موقع مرجعي ← JSON + ملخص Markdown.

لكل صفحة: الحالة، العنوان، الوصف، canonical، hreflang، OG، H1/H2/H3، عدد الكلمات،
أنواع JSON-LD، روابط واتساب ونصها الجاهز، روابط الهاتف، الصور (العدد/بلا alt/loading)،
الروابط الداخلية، حجم HTML، وسكربتات/خطوط/فيديو.

الاستخدام:  python3 tools/research/crawl_seo.py keifaldiafa.com [asoulaldiafa.com ...]
المخرجات:  docs/research/reference-sites/<site>/pages.json  +  seo-summary.md
"""
import json, re, sys, urllib.parse, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UA = "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Mobile Safari/537.36"


def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ar,en;q=0.8"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", "ignore"), dict(r.headers)


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.d = {"title": "", "meta": {}, "links": [], "h": {"h1": [], "h2": [], "h3": []}, "imgs": [],
                  "a": [], "jsonld": [], "scripts": 0, "videos": 0, "text": []}
        self._t = None; self._buf = []; self._skip = 0; self._ld = False

    def handle_starttag(self, tag, at):
        at = dict(at)
        if tag in ("script", "style", "noscript"):
            self._skip += 1
            if tag == "script":
                self.d["scripts"] += 1
                if at.get("type") == "application/ld+json":
                    self._ld = True; self._buf = []
        elif tag == "title" or tag in ("h1", "h2", "h3"):
            self._t = tag; self._buf = []
        elif tag == "meta":
            k = at.get("name") or at.get("property")
            if k: self.d["meta"][k.lower()] = at.get("content", "")
        elif tag == "link":
            self.d["links"].append(at)
        elif tag == "img":
            self.d["imgs"].append({"src": at.get("src", ""), "alt": at.get("alt"), "loading": at.get("loading"),
                                   "w": at.get("width"), "h": at.get("height"), "fetchpriority": at.get("fetchpriority")})
        elif tag == "a" and at.get("href"):
            self.d["a"].append(at["href"])
        elif tag == "video":
            self.d["videos"] += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"):
            if tag == "script" and self._ld:
                self.d["jsonld"].append("".join(self._buf)); self._ld = False
            self._skip = max(0, self._skip - 1)
        elif tag == self._t:
            txt = re.sub(r"\s+", " ", "".join(self._buf)).strip()
            if tag == "title": self.d["title"] = txt
            else: self.d["h"][tag].append(txt)
            self._t = None

    def handle_data(self, data):
        if self._ld or self._t: self._buf.append(data)
        if not self._skip: self.d["text"].append(data)


def ld_types(blocks):
    out = []
    def walk(o):
        if isinstance(o, dict):
            t = o.get("@type")
            if t: out.extend(t if isinstance(t, list) else [t])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for b in blocks:
        try: walk(json.loads(b))
        except Exception: out.append("INVALID_JSON")
    return out


def page(site, path):
    url = f"https://{site}{urllib.parse.quote(path)}"
    try:
        st, html, hd = get(url)
    except Exception as e:
        return {"path": path, "error": str(e)[:200]}
    p = P(); p.feed(html); d = p.d
    words = len(re.findall(r"[\u0600-\u06FFA-Za-z]{2,}", " ".join(d["text"])))
    wa = [urllib.parse.unquote(a) for a in d["a"] if "wa.me" in a or "whatsapp" in a]
    wa_text = sorted({urllib.parse.parse_qs(urllib.parse.urlparse(a).query).get("text", [""])[0] for a in wa} - {""})
    internal = {urllib.parse.unquote(a.split("#")[0]) for a in d["a"] if a.startswith("/") or site in a}
    canon = next((l.get("href") for l in d["links"] if l.get("rel") == "canonical"), None)
    hreflang = [l.get("hreflang") for l in d["links"] if l.get("hreflang")]
    fonts = sorted({l.get("href", "").split("?")[0] for l in d["links"] if "font" in (l.get("href", "") + l.get("as", ""))})
    return {"path": path, "status": st, "bytes": len(html), "title": d["title"], "title_len": len(d["title"]),
            "description": d["meta"].get("description", ""), "desc_len": len(d["meta"].get("description", "")),
            "canonical": urllib.parse.unquote(canon) if canon else None, "hreflang": hreflang,
            "og_image": d["meta"].get("og:image"), "robots": d["meta"].get("robots"),
            "h1": d["h"]["h1"], "h2": d["h"]["h2"], "h3": d["h"]["h3"][:30], "words": words,
            "jsonld_types": ld_types(d["jsonld"]), "jsonld_raw": d["jsonld"][:6],
            "whatsapp_links": len(wa), "whatsapp_texts": wa_text, "tel_links": sum(a.startswith("tel:") for a in d["a"]),
            "imgs": len(d["imgs"]), "imgs_no_alt": sum(1 for i in d["imgs"] if not i["alt"]),
            "imgs_lazy": sum(1 for i in d["imgs"] if i["loading"] == "lazy"),
            "img_alts": [i["alt"] for i in d["imgs"] if i["alt"]][:40],
            "internal_links": len(internal), "scripts": d["scripts"], "videos": d["videos"], "fonts": fonts,
            "server": hd.get("server") or hd.get("Server")}


def main():
    for site in sys.argv[1:]:
        _, sm, _ = get(f"https://{site}/sitemap.xml")
        paths = [re.sub(r"^https?://[^/]+", "", urllib.parse.unquote(u)) or "/" for u in re.findall(r"<loc>(.*?)</loc>", sm)]
        with ThreadPoolExecutor(8) as ex:
            pages = list(ex.map(lambda p: page(site, p), paths))
        out = ROOT / "docs/research/reference-sites" / site
        out.mkdir(parents=True, exist_ok=True)
        (out / "pages.json").write_text(json.dumps(pages, ensure_ascii=False, indent=1), encoding="utf-8")
        ok = [p for p in pages if "error" not in p]
        types = Counter(t for p in ok for t in p["jsonld_types"])
        md = [f"# {site} — ملخص SEO آلي", f"> `tools/research/crawl_seo.py` · {len(pages)} صفحة في الخريطة · {len(ok)} نجحت", "",
              "## إحصاءات", "| المقياس | القيمة |", "|---|---|",
              f"| متوسط الكلمات/صفحة | {sum(p['words'] for p in ok)//max(1,len(ok))} |",
              f"| صفحات بلا وصف | {sum(1 for p in ok if not p['description'])} |",
              f"| صفحات بعنوان > 60 حرفاً | {sum(1 for p in ok if p['title_len']>60)} |",
              f"| صفحات بلا H1 / بأكثر من H1 | {sum(1 for p in ok if not p['h1'])} / {sum(1 for p in ok if len(p['h1'])>1)} |",
              f"| عناوين مكررة | {len(ok)-len({p['title'] for p in ok})} |",
              f"| صور بلا alt (إجمالي) | {sum(p['imgs_no_alt'] for p in ok)} من {sum(p['imgs'] for p in ok)} |",
              f"| صفحات فيها رسالة واتساب جاهزة | {sum(1 for p in ok if p['whatsapp_texts'])} |",
              f"| hreflang | {sorted({h for p in ok for h in p['hreflang']}) or 'لا يوجد'} |",
              f"| أنواع JSON-LD | {dict(types.most_common())} |", "",
              "## الصفحات", "| المسار | العنوان | H1 | كلمات | JSON-LD | واتساب |", "|---|---|---|---|---|---|"]
        for p in ok:
            md.append(f"| `{p['path']}` | {p['title'][:70]} ({p['title_len']}) | {(p['h1'] or ['—'])[0][:50]} | {p['words']} | "
                      f"{','.join(sorted(set(p['jsonld_types'])))[:60]} | {p['whatsapp_links']} |")
        for p in pages:
            if "error" in p: md.append(f"| `{p['path']}` | ❌ {p['error']} | | | | |")
        (out / "seo-summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        print(f"{site}: {len(ok)}/{len(pages)} pages · avg words {sum(p['words'] for p in ok)//max(1,len(ok))} · jsonld {dict(types.most_common(8))}")


if __name__ == "__main__":
    main()
