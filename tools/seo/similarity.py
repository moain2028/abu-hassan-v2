#!/usr/bin/env python3
"""Near-duplicate check for the built site (Google doorway / scaled-content guard).

For every page in site/dist: take <main>, drop shared "chrome" blocks (header, footer, [data-chrome] modules that are
identical site-wide navigation units, JSON-LD, scripts), normalise Arabic, build 5-word shingles, then compute Jaccard
similarity for every pair of pages of the SAME template (city×city, service×service …). Rule from the master study:
unique body text similarity must stay < 30 %.
Usage: python3 tools/seo/similarity.py [site/dist]  → prints worst pairs + a summary; exit 1 if any pair ≥ 0.30
"""
import os, re, sys, html, itertools
from html.parser import HTMLParser

DIST = sys.argv[1] if len(sys.argv) > 1 else 'site/dist'

class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.depth = 0; self.skip = 0; self.out = []; self.in_main = False
    def handle_starttag(self, t, a):
        a = dict(a)
        if t == 'main': self.in_main = True
        if self.skip: self.skip += 1 if t not in ('img', 'br', 'source', 'input', 'meta', 'link') else 0; return
        if t in ('script', 'style', 'svg', 'nav', 'header', 'footer', 'form', 'select') or 'data-chrome' in a:
            if t not in ('img', 'br'): self.skip = 1
    def handle_endtag(self, t):
        if self.skip: self.skip -= 1
        if t == 'main': self.in_main = False
    def handle_data(self, d):
        if self.in_main and not self.skip: self.out.append(d)

def norm(s):
    s = re.sub(r'[\u064B-\u0652\u0640]', '', s)            # tashkeel, tatweel
    s = re.sub('[إأآ]', 'ا', s).replace('ة', 'ه').replace('ى', 'ي')
    return re.findall(r'[\u0600-\u06FF]+|\d+', s)

def shingles(w, k=5): return {' '.join(w[i:i + k]) for i in range(max(0, len(w) - k + 1))}

pages = {}
for root, _, fs in os.walk(DIST):
    for f in fs:
        if f == 'index.html':
            u = '/' + os.path.relpath(root, DIST).replace('.', '').strip('/') + '/'
            u = '/' if u == '//' else u
            p = Text(); p.feed(open(os.path.join(root, f), encoding='utf-8').read())
            w = norm(html.unescape(' '.join(p.out)))
            pages[u] = (w, shingles(w))

groups = {}
for u in pages:
    parts = u.strip('/').split('/')
    key = parts[0] + '/*' if len(parts) == 2 else 'top'
    groups.setdefault(key, []).append(u)

worst_all = 0; rows = []
for g, us in sorted(groups.items()):
    if len(us) < 2 or g == 'top': continue
    pairs = []
    for a, b in itertools.combinations(us, 2):
        A, B = pages[a][1], pages[b][1]
        j = len(A & B) / max(1, len(A | B)); pairs.append((j, a, b))
    pairs.sort(reverse=True)
    words = sorted(len(pages[u][0]) for u in us)
    worst_all = max(worst_all, pairs[0][0])
    rows.append((g, len(us), words[0], words[len(words) // 2], pairs[0]))
print(f"{'template':<16}{'pages':>6}{'min words':>11}{'median':>8}   worst pair (Jaccard, 5-word shingles)")
for g, n, mn, md, (j, a, b) in rows:
    print(f"{g:<16}{n:>6}{mn:>11}{md:>8}   {j:6.1%}  {a} ↔ {b}")
print(f"\nmax similarity between two pages of the same template: {worst_all:.1%} (rule: < 30%)")
sys.exit(1 if worst_all >= .30 else 0)
