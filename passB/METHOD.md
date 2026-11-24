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
- Vol IX: every page from scan 183 to 245 was viewed. Root verses run on scan pp. 183-243. `tools/lines.py`, `tools/vc.py` and `tools/vy.py` find the large-type text lines so that each verse could be cropped whole; some first crops cut a line and were redone, and each was checked by eye before the record was written.
- Vol IX numbering: verses 22 and 23 (p190) carry no printed number, only a bare ॥, so they are numbered by position with `n_printed: false`. Printed 78 is skipped (the print goes from ॥७७॥ on p213 to ॥७९॥ on p214), so no record 78 was made. Verse 154 is printed as ॥५४॥, recorded with a sic note under n = 154.
- Vol IX speaker formulas: where a formula opens a record (श्रीभैरव्युवाच v1, भैरव उवाच v7, श्रीभैरवी उवाच v22, श्रीभैरवी v160), it goes in `speaker` only. Where it falls inside a record after a spill-over half-line (श्रीभैरव उवाच v24, श्रीभैरवी उवाच v140, श्रीभैरव उवाच v142), it is also kept in `deva`, as was done for Vol VIII.
- Footnotes that give variant readings (Vol IX, e.g. on 79, 84, 105, 112, 113, 116) were not transcribed. Where it helps, a record's notes say that the footnote exists.
- Lead-ins such as अपरामाह and अथ द्वितीयामाह are commentary type and were not transcribed.
- No OCR was used: tesseract was never run. Pages were located by eye from montages.

## Totals
- End: 2026-11-24 (UTC).
- vol8.json: 163 records (printed 1-163, no gaps).
- vol9.json: 160 records (1-161; printed 78 skipped in the print; 22 and 23 unnumbered in the print).
- No `[?]` was needed. 8 uncertain readings are listed in the records (Vol VIII: 65, 95; Vol IX: 49, 79, 94, 116, 121, 154).
