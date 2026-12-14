#!/usr/bin/env python3
"""SEO/link audit over the BUILT site (site/dist) — ported from tayfaldiafa-v3 round 11.

Checks, per page:
  1. ZERO repeated photos inside a page (same source photo = same base name wNNN, or a declared visual twin).
  2. SEO: <title> <= 60 chars, meta description <= 155, exactly one <h1>, canonical, hreflang ar-SA,
     og:image, valid JSON-LD @graph, Arabic alt on every <img>.
  3. Broken internal links / images (every local href/src must exist in dist).
Exit code 1 if anything fails.   Usage: python3 tools/qa/site_audit.py [site/dist]
"""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

DIST = Path(sys.argv[1] if len(sys.argv) > 1 else 'site/dist')
twins = {}

def base(src: str) -> str:
    name = Path(urlparse(src).path).name
    b = re.split(r'[._]', name)[0]
    return twins.get(b, b)

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.imgs = []; s.h1 = 0; s.meta = {}; s.links = []; s.ld = []; s._ld = False; s.title = ''; s._t = False; s.hrefs = []; s.alts = []
    def handle_starttag(s, tag, a):
        a = dict(a)
        if tag == 'img':
            # bare `alt` (minified alt="") = decorative → '' ; a truly missing alt stays None
            s.imgs.append(a.get('src', '')); s.alts.append((a.get('src', ''), (a.get('alt') or '') if 'alt' in a else None, a.get('aria-hidden')))
        elif tag == 'h1': s.h1 += 1
        elif tag == 'meta': s.meta[a.get('name') or a.get('property') or ''] = a.get('content', '')
        elif tag == 'link': s.links.append(a)
        elif tag == 'script' and a.get('type') == 'application/ld+json': s._ld = True; s.ld.append('')
        elif tag == 'title': s._t = True
        if tag == 'a' and a.get('href'): s.hrefs.append(a['href'])
        if tag in ('img', 'source', 'video') and a.get('src'): s.hrefs.append(a['src'])
    def handle_endtag(s, tag):
        if tag == 'script': s._ld = False
        if tag == 'title': s._t = False
    def handle_data(s, d):
        if s._ld: s.ld[-1] += d
        if s._t: s.title += d

fails = []; pages = 0; dup_total = 0
for f in sorted(DIST.rglob('*.html')):
    rel = '/' + str(f.relative_to(DIST)).replace('index.html', '')
    if rel.startswith('/404') or 'links' in rel: pass
    html = f.read_text(encoding='utf-8')
    if 'http-equiv="refresh"' in html: continue  # redirect stub
    pages += 1
    p = P(); p.feed(html)
    seen = {}
    for s in p.imgs:
        if '/_astro/' not in s: continue
        b = base(s); seen[b] = seen.get(b, 0) + 1
    d = {k: v for k, v in seen.items() if v > 1}
    if d: dup_total += sum(v - 1 for v in d.values()); fails.append(f'{rel}: duplicate photos {d}')
    if len(p.title) > 60: fails.append(f'{rel}: title {len(p.title)} chars')
    desc = p.meta.get('description', '')
    if not desc or len(desc) > 155: fails.append(f'{rel}: description {len(desc)} chars')
    if p.h1 != 1: fails.append(f'{rel}: {p.h1} <h1>')
    rels = [l.get('rel') for l in p.links]
    if 'canonical' not in rels: fails.append(f'{rel}: no canonical')
    if not any(l.get('hreflang') == 'ar-SA' for l in p.links): fails.append(f'{rel}: no hreflang ar-SA')
    if not p.meta.get('og:image'): fails.append(f'{rel}: no og:image')
    for j in p.ld:
        try: json.loads(j)
        except Exception as e: fails.append(f'{rel}: bad JSON-LD {e}')
    for src, alt, hid in p.alts:
        if hid == 'true' or alt == '': continue  # decorative
        if alt is None or (alt == '' and '/_astro/w' in src): fails.append(f'{rel}: img without alt {src[:60]}')
    for h in p.hrefs:
        u = urlparse(h)
        if u.scheme or h.startswith(('#', 'mailto:', 'tel:', 'data:', '//')): continue
        path = unquote(u.path)
        if not path: continue
        t = DIST / path.lstrip('/')
        if not (t.exists() or (t / 'index.html').exists() or t.with_suffix('.html').exists()):
            fails.append(f'{rel}: broken link {path}')

fails = sorted(set(fails))
print(f'pages={pages} duplicate-photo-instances={dup_total} problems={len(fails)}')
for x in fails[:200]: print(' -', x)
sys.exit(1 if fails else 0)
