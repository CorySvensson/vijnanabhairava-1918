#!/bin/sh
# Locate candidate root-verse lines (indented, large type) on each page with tesseract layout only.
# Output: passA/pages/locate/<page>.tsv (git-ignored). OCR text is used only to find verses.
mkdir -p passA/pages/locate
for f in passA/pages/p-*.png; do
  b=$(basename "$f" .png)
  [ -s "passA/pages/locate/$b.tsv" ] || tesseract "$f" "passA/pages/locate/$b" -l san --psm 4 tsv >/dev/null 2>&1
done
