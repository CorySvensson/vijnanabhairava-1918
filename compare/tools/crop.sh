#!/bin/sh
# crop.sh PAGE X Y W H OUTNAME : 400-dpi crop of one scan page of source/ksts8_9.pdf into compare/crops/OUTNAME.png
# X Y W H are pixel coordinates at 400 dpi.
set -e
p=$1; x=$2; y=$3; w=$4; h=$5; out=$6
pdftoppm -r 400 -gray -png -f "$p" -l "$p" -x "$x" -y "$y" -W "$w" -H "$h" -singlefile source/ksts8_9.pdf "compare/crops/$out"
