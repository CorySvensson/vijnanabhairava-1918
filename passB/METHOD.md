# Pass B method

Start: 2026-11-24 07:44 UTC.

## Input and tools
- Only input: `source/ksts8_9.pdf` (246 scan pages).
- `tools/render.sh`: pdftoppm page render. Overview pages were rendered at 100 dpi gray into `pages/` (git-ignored) and read by eye.
- `tools/rules.py`: finds the short horizontal rules framing root-verse blocks (used only as a rough page finder; it misses some rules, so every page in range was viewed).
- `tools/crop.py`: renders a page at 400 dpi and saves a 16-level gray crop to `crops/v<vol>_<verse>_p<page>.png`. One crop per verse per page it occupies (a crop may show neighbouring verses of the same block).
- `tools/rec.py`: writes/replaces one record in `vol8.json` / `vol9.json`; the JSON is saved after every verse.
- No OCR text was used in the transcription.

## Rules followed
As set in the task brief: one record per printed verse number, running from just after the previous printed number up to and including its own; speaker lines kept inside `deva` and also given in `speaker`; lines joined with one space; line-break hyphens kept as `-` with no space; one space before a daṇḍa; verse-number groups as printed; misprints kept with a "sic" note; unclear letters as `[?]`.
Punctuation other than daṇḍas (e.g. `?`) is kept with the spacing it shows on the page.

## Log
