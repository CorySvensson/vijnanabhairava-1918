#!/usr/bin/env python3
"""Stack several crops vertically (half size) into passB/pages/chk.png for reading.
usage: python3 passB/tools/stack.py <crop.png> ..."""
import sys
from PIL import Image, ImageDraw
ims = [Image.open(f).convert("L") for f in sys.argv[1:]]
ims = [im.resize((im.width // 2, im.height // 2)) for im in ims]
W = Image.new("L", (max(i.width for i in ims), sum(i.height + 8 for i in ims)), 255)
y = 0; d = ImageDraw.Draw(W)
for im in ims:
    W.paste(im, (0, y)); y += im.height; d.line((0, y + 3, W.width, y + 3), fill=0, width=3); y += 8
W.save("passB/pages/chk.png")
