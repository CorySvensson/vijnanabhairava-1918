#!/usr/bin/env python3
"""Crop the text-line bands whose top lies in [y0,y1) (fractions) of a 400-dpi page into
passB/crops/<name>_p<page>.png.  usage: python3 passB/tools/vy.py <page> <name> <y0> <y1> [...]"""
import sys
import numpy as np
from PIL import Image
p = sys.argv[1]
im = Image.open(f"passB/pages/p{p}_400.png").convert("L")
a = np.array(im) < 128; h, w = a.shape
on = a[:, int(0.08 * w):int(0.95 * w)].sum(1) > 25
bands = []; y = 0
while y < h:
    if on[y]:
        s = y
        while y < h and on[y]: y += 1
        if y - s > 25: bands.append((s, y))
    y += 1
args = sys.argv[2:]
for k in range(0, len(args), 3):
    name, y0, y1 = args[k], float(args[k + 1]) * h, float(args[k + 2]) * h
    sel = [b for b in bands if y0 <= b[0] < y1]
    s, e = sel[0][0] - 30, sel[-1][1] + 30
    c = im.crop((int(0.04 * w), max(0, s), int(0.97 * w), min(h, e))).quantize(16)
    out = f"passB/crops/{name}_p{p}.png"; c.save(out, optimize=True); print(out, len(sel))
