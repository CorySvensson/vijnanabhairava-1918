#!/usr/bin/env python3
"""Find short horizontal rules (the lines that frame root-verse blocks) on 100-dpi gray pages.
usage: python3 passB/tools/rules.py <page> [<page> ...]  -> prints page and rule y-fractions"""
import sys
from PIL import Image
import numpy as np
for p in sys.argv[1:]:
    im = np.array(Image.open(f"passB/pages/g-{int(p):03d}.pgm")) < 110
    h, w = im.shape
    rules = []
    for y in range(h):
        row = im[y]
        # longest dark run
        best = cur = 0
        for v in row:
            cur = cur + 1 if v else 0
            best = max(best, cur)
        if best > 0.15 * w and row.sum() < best * 1.3:
            if not rules or y - rules[-1][1] > 3:
                rules.append([y, y, best])
            else:
                rules[-1][1] = y
    print(p, [(round(a / h, 3), round(c / w, 2)) for a, b, c in rules])
