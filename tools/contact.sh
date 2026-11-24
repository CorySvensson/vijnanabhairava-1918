#!/bin/sh
# Contact sheet of page renders (used only to spot pages carrying large-type root verses).
# Usage: tools/contact.sh FIRST LAST  -> passA/pages/contact_FIRST_LAST.png (git-ignored)
F=$1; L=$2; files=""
for i in $(seq "$F" "$L"); do files="$files passA/pages/p-$(printf %03d "$i").png"; done
montage $files -tile 4x -geometry 400x640+6+6 -label '%f' "passA/pages/contact_${F}_${L}.png"
