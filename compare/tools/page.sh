#!/bin/sh
# page.sh PAGE : 100-dpi overview render of one scan page into compare/pages/ (git-ignored)
set -e
pdftoppm -r 100 -gray -png -f "$1" -l "$1" -singlefile source/ksts8_9.pdf "compare/pages/p$1"
