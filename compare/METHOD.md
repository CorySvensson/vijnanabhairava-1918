# Compare and establishment method

Start: 2026-11-24T08:30Z (UTC).

## Rules
- The only authority is the page image of `source/ksts8_9.pdf`. No other edition, e-text, translation, transcription or web page was opened; readings were decided from the print alone, not from memory of the text.
- `compare/diff_passes.py` lists every difference between `passA/` and `passB/` in `compare/differences.tsv`.
- Every row was looked at on a 400-dpi crop made with `compare/tools/crop.sh` (pdftoppm -r 400 -x -y -W -H) into `compare/crops/c_<vol>_<n>_<k>.png`; overview pages at 100 dpi were made with `compare/tools/page.sh` into `compare/pages/` (git-ignored) only to find the coordinates.
- Decisions are in `compare/decisions.tsv`; convention-only rows are settled by `compare/CONVENTIONS.md`, applied to every record of both volumes.

## Log
