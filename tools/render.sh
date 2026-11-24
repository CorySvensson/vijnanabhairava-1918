#!/bin/sh
# Render pages of the scan to grayscale PNG at 150 dpi.
# Usage: tools/render.sh FIRST LAST [OUTDIR] [DPI]
# Run from the repository root. Paths are relative.
set -e
FIRST="$1"; LAST="$2"; OUT="${3:-passA/pages}"; DPI="${4:-150}"
mkdir -p "$OUT"
pdftoppm -f "$FIRST" -l "$LAST" -r "$DPI" -gray -png source/ksts8_9.pdf "$OUT/p"
