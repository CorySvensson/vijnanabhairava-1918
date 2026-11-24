#!/bin/sh
# Render one PDF page of the scan to passB/pages/ at a given dpi.
# usage: sh passB/tools/render.sh <page> [dpi]   (run from repository root)
p=$1; d=${2:-100}
pdftoppm -f "$p" -l "$p" -r "$d" -png source/ksts8_9.pdf "passB/pages/p${p}_${d}" -singlefile
