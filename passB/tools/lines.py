#!/usr/bin/env python3
"""List text-line bands on a 400-dpi page (rendered by crop.py) as y-fractions with their heights,
so verse lines (large type) can be told from commentary lines and cropped one verse at a time.
usage: python3 passB/tools/lines.py <page> [y0 y1]"""
import sys
import numpy as np
from PIL import Image
p = sys.argv[1]
im = np.array(Image.open(f"passB/pages/p{p}_400.png").convert("L")) < 128
h, w = im.shape
y0, y1 = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (0.0, 1.0)
prof = im[:, int(0.08 * w):int(0.95 * w)].sum(1)
on = prof > 25
bands = []; y = int(y0 * h)
while y < int(y1 * h):
    if on[y]:
        s = y
        while y < h and on[y]: y += 1
        if y - s > 25: bands.append((s, y))
    y += 1
for i, (s, e) in enumerate(bands):
    xs = np.where(im[s:e].any(0))[0]
    print(i, round(s / h, 4), round(e / h, 4), e - s, "x", round(xs[0] / w, 2), round(xs[-1] / w, 2))
