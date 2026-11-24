#!/usr/bin/env python3
"""diff_passes.py: compare passA and passB record by record (same printed number), word by word, after normalising
whitespace and daṇḍa spacing only. Writes compare/differences.tsv (vol, n, kind, passA, passB, scan_page). Relative paths only."""
import json, re, difflib
def recs(p):
    d = json.load(open(p, encoding='utf-8'))
    return {r['n']: r for r in (d if isinstance(d, list) else next(v for v in d.values() if isinstance(v, list)))}
def norm(s): return ' '.join(re.sub(r'\s*([।॥])\s*', r' \1 ', s or '').split())
out = open('compare/differences.tsv', 'w', encoding='utf-8'); out.write('vol\tn\tkind\tpassA\tpassB\tscan_page\n'); tot = 0
for vol in ('vol8', 'vol9'):
    A, B = recs(f'passA/{vol}.json'), recs(f'passB/{vol}.json')
    for n in sorted(set(A) | set(B), key=lambda x: (str(type(x)), x)):
        a, b = A.get(n), B.get(n)
        if not a or not b:
            out.write(f"{vol}\t{n}\tmissing_in_{'A' if not a else 'B'}\t{(a or {}).get('deva','')}\t{(b or {}).get('deva','')}\t{(a or b).get('scan_page')}\n"); tot += 1; continue
        for fld in ('speaker', 'deva'):
            wa, wb = norm(a.get(fld)).split(), norm(b.get(fld)).split()
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
                if op != 'equal':
                    out.write(f"{vol}\t{n}\t{fld}:{op}\t{' '.join(wa[i1:i2])}\t{' '.join(wb[j1:j2])}\t{a.get('scan_page')}\n"); tot += 1
print('differences', tot)
