# Compare and establishment method

Start: 2026-11-24T08:30Z (UTC; wall-clock times of an automated model session).

## Rules
- The only authority is the page image of `source/ksts8_9.pdf`. No other edition, e-text, translation, transcription or web page was opened, and readings were decided by comparing letter shapes on the page. The model that read the page may still carry a memory of this well-known text: the later cross-check (X01, X04, X05) shows both passes replacing misprints with the expected word.
- `compare/diff_passes.py` lists every difference between `passA/` and `passB/` in `compare/differences.tsv`.
- Every row was looked at on a 400-dpi crop made with `compare/tools/crop.sh` (pdftoppm -r 400 -x -y -W -H) into `compare/crops/c_<vol>_<n>_<k>.png`; overview pages at 100 dpi were made with `compare/tools/page.sh` into `compare/pages/` (git-ignored) only to find the coordinates.
- Decisions are in `compare/decisions.tsv`; convention-only rows are settled by `compare/CONVENTIONS.md`, applied to every record of both volumes.

## Log
- `compare/diff_passes.py` was re-run: 28 rows, identical to the committed `compare/differences.tsv`.
- Each row was located on a 100-dpi overview page, then cropped at 400 dpi; where a letter was small, the same place was also rendered at 800 dpi into `compare/pages/` (git-ignored) for a closer look, and where a letter shape had to be compared, a second 400-dpi crop of the same letter elsewhere in the root text was committed (D07, D11, D21, D25).
- The embedded page images of the scan are only 96 ppi (`pdfimages -list`), so 400-dpi renders are upsampled; fine distinctions inside compact ligatures stay at the limit of what the scan holds (D11, D21, D25 carry a note).
- Speaker lines and punctuation spacing were settled by one convention each (`compare/CONVENTIONS.md` C1, C2), applied to every record of both volumes by `compare/tools/establish.py`; page fields by C3.
- `compare/tools/establish.py` builds the established text twice, once from pass A and once from pass B, each with the settled readings patched in, and stops unless both results are identical. This check found one difference that `diff_passes.py` does not list, because its normalisation removes spacing around daṇḍas: the spacing inside the number group of Vol VIII 17. It was settled from the page as D29.
- The two passes agree on the first scan page of every record; pass A recorded only the first page, pass B all pages, so the established `scan_page`/`printed_page` follow pass B (C3).
- Notes: the established records keep both passes' notes and uncertainty entries, prefixed [A] or [B]; entries a decision proved wrong are dropped (Vol VIII 17, 95, 107, 137; Vol IX 23, 41, 146) and the compare step's own entries are prefixed [C].
- `compare/tools/deva2iast.py` (standard library only, with a built-in self-test, and stopping on any character outside its table) writes `established/vol8_iast.txt` and `vol9_iast.txt` from the `deva` field.

## Problems
- Several first crops missed their line (coordinates estimated from the 100-dpi overview) and were redone under the same name; only the final crop of each is kept.
- One difference (D29) was missed by the diff script's normalisation and was caught only at the build step.

## Totals
- Rows settled: 29 (28 from `differences.tsv` + D29).
- Text rows: 17 (A 6: D09, D12, D20, D24, D25, D29; B 11: D07, D08, D10, D11, D13, D18, D19, D21, D22, D23, D28). Convention rows: 12 (D01-D06, D14-D17, D26, D27; the convention matched pass A in 8 and pass B in 4). Neither (a reading different from both passes): 0 rows.
- Rows where the print is not fully clear (kept with a note): D11 (Vol VIII 107 त्यक्त्वा), D21 (Vol IX 41 तन्त्र्यादि…), D25 (Vol IX 116 रणद्रुते).
- Established records: Vol VIII 163 (15 touched by decisions), Vol IX 160 (12 touched by decisions). No `[?]` remains in the text.

End: 2026-11-24T08:40Z (UTC).
