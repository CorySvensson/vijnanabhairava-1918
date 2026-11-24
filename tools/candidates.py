#!/usr/bin/env python3
"""List pages with candidate root-verse lines from tesseract TSV layout (line boxes only; no text used).
Root verses are printed in large type (line height >= 75 px at 150 dpi) with pādas staggered: consecutive indented lines alternate
their left edge by >= 60 px. Quoted verses in the commentary are indented but not staggered.
Prints: page, number of staggered pairs, top y of first and last staggered line."""
import glob, os, csv
for f in sorted(glob.glob("passA/pages/locate/p-*.tsv")):
    rows = list(csv.reader(open(f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    L = []
    for r in rows[1:]:
        if len(r) < 12 or r[0] != "4": continue
        l, t, w, h = map(int, r[6:10])
        if t >= 250 and l >= 330 and h >= 75 and w < 1000: L.append((t, l))
    L.sort(); ys = []
    for a, b in zip(L, L[1:]):
        if abs(a[1] - b[1]) >= 60 and b[0] - a[0] < 160: ys += [a[0], b[0]]
    print(os.path.basename(f)[:-4], len(ys)//2, min(ys) if ys else "", max(ys) if ys else "")
