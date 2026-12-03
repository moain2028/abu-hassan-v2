#!/usr/bin/env python3
"""فحص site/src/data/photos.ts: كل import موجود، المفاتيح فريدة وتطابق src، التصنيفات صحيحة."""
import collections, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
ts = ROOT / 'site/src/data/photos.ts'
s = ts.read_text(encoding='utf-8')
CATS = {'qahwajiin', 'qahwajiyat', 'rasmi', 'kosha', 'makatib', 'shaabi', 'tumur', 'buffet', 'idda', 'taqm'}
imps = re.findall(r"import (p_\w+) from '(\.\./assets/photos/[^']+)';", s)
ents = re.findall(r"^  (\w+): \{ src: (p_\w+), alt: '([^']+)', cat: '(\w+)'", s, re.M)
err = []
err += [f'missing file: {p}' for _, p in imps if not (ts.parent / p).resolve().exists()]
err += [f'key/src mismatch: {k}' for k, src, *_ in ents if src != 'p_' + k]
err += [f'bad cat: {k} {c}' for k, _, _, c in ents if c not in CATS]
err += [f'dupe key: {k}' for k, n in collections.Counter(e[0] for e in ents).items() if n > 1]
if {a for a, _ in imps} != {e[1] for e in ents}:
    err.append('imports and entries differ')
print(f'imports={len(imps)} entries={len(ents)} errors={len(err)}')
for e in err:
    print(' ', e)
sys.exit(1 if err else 0)
