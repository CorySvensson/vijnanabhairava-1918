#!/usr/bin/env python3
"""List pages with candidate root-verse or speaker lines from tesseract TSV layout (line boxes only).
Verse line: left >= 350 px, height >= 55, top >= 250, width < 1000.
Speaker-like line: left >= 280, height >= 85, width < 700."""
import glob, os, csv
for f in sorted(glob.glob("passA/pages/locate/p-*.tsv")):
    rows = list(csv.reader(open(f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    v = []; s = []
    for r in rows[1:]:
        if len(r) < 12 or r[0] != "4": continue
        l, t, w, h = map(int, r[6:10])
        if t < 250: continue
        if l >= 350 and h >= 55 and w < 1000: v.append(t)
        elif l >= 280 and h >= 85 and w < 700: s.append(t)
    print(os.path.basename(f)[:-4], len(v), "S" if s else "", v[:1], v[-1:], s)
