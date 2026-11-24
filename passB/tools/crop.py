#!/usr/bin/env python3
"""Crop regions of pages rendered at 400 dpi into passB/crops/ (16-level gray PNG).
usage (from repository root):
  python3 passB/tools/crop.py <name>:<page>:<y0>:<y1>[:<x0>:<x1>] ...
name is e.g. v8_12 (the _p<page> suffix is added); y/x are fractions of the page."""
import os, subprocess, sys
from PIL import Image
for spec in sys.argv[1:]:
    parts = spec.split(":")
    name, p = parts[0], parts[1]
    y0, y1 = float(parts[2]), float(parts[3])
    x0, x1 = (float(parts[4]), float(parts[5])) if len(parts) > 5 else (0.12, 0.92)
    src = f"passB/pages/p{p}_400.png"
    if not os.path.exists(src):
        subprocess.run(["pdftoppm", "-f", p, "-l", p, "-r", "400", "-gray", "-png",
                        "source/ksts8_9.pdf", f"passB/pages/p{p}_400", "-singlefile"], check=True)
    im = Image.open(src).convert("L"); w, h = im.size
    c = im.crop((int(x0*w), int(y0*h), int(x1*w), int(y1*h))).quantize(16)
    out = f"passB/crops/{name}_p{p}.png"
    c.save(out, optimize=True)
    print(out, c.size, os.path.getsize(out))
