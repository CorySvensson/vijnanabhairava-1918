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
- Vol VIII: every page from scan 14 to 155 was viewed (overview montages at 100 dpi, then 400-dpi crops of each root block). Root verses run 1-163 on scan pp. 14-154, with no gaps or repeats in the printed numbers.
- Vol VIII speaker formulas: श्रीदेव्युवाच before v22 and श्रीभैरव उवाच before v24 are printed in commentary type outside the root blocks, so they go in `speaker` but not in `deva`. श्रीदेवी उवाच (v142, v161) and श्रीभैरव उवाच (v144) are printed in root-verse type, so they are kept inside `deva` as well.
- Vol VIII half-line spill-over: several root blocks begin with a half-line that follows the previous printed number (v142, 143, 144, 161). As the convention requires, these go in the next numbered record. The commentary's own closing numbers sometimes disagree (e.g. it closes the half-line at the top of p140 with ॥ १४२ ॥); this is noted in the record.
- Early in the work some crops were overwritten when a later crop with the same name was made; the final crop kept for each verse/page is the one the record relies on.
