#!/usr/bin/env python3
"""Side-by-side overview of several 100-dpi pages (for locating root-verse blocks only).
usage: python3 passB/tools/montage.py <page> ... -> passB/pages/m.png"""
import sys
from PIL import Image, ImageDraw
ps = [int(a) for a in sys.argv[1:]]
ims = [Image.open(f"passB/pages/g-{p:03d}.png").convert("L") for p in ps]
ims = [im.resize((im.width * 55 // 100, im.height * 55 // 100)) for im in ims]
W = Image.new("L", (sum(i.width for i in ims), ims[0].height + 30), 255)
d = ImageDraw.Draw(W); x = 0
for p, im in zip(ps, ims):
    W.paste(im, (x, 30)); d.text((x + 10, 5), f"scan {p}", fill=0); x += im.width
W.save("passB/pages/m.png")
