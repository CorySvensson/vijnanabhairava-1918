#!/usr/bin/env python3
"""Crop text lines i..j (indices from lines.py over the whole page) of a 400-dpi page into
passB/crops/<name>_p<page>.png.  usage: python3 passB/tools/vc.py <page> <name> <i> <j> [...more name i j]"""
import sys, subprocess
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
    name, i, j = args[k], int(args[k + 1]), int(args[k + 2])
    s, e = bands[i][0] - 30, bands[j][1] + 30
    c = im.crop((int(0.04 * w), max(0, s), int(0.97 * w), min(h, e))).quantize(16)
    out = f"passB/crops/{name}_p{p}.png"; c.save(out, optimize=True); print(out)
