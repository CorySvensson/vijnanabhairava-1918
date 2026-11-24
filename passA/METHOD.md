# Pass A method

Start: 2026-11-24T07:18Z (UTC).

## Inputs
- Only `source/ksts8_9.pdf` (checksum in `source/SHA256.txt`). No other edition, e-text, transcription or web page was opened.

## Tools
- `tools/render.sh`: pdftoppm, 150 dpi grayscale, renders into `passA/pages/` (git-ignored).
- `tesseract -l san` was run on page images only to locate verses (verse numbers, speaker lines). No OCR text was copied into the transcription.
- Transcription: each root verse was read by eye from the rendered page image (and from higher-resolution crops where letters were small) and typed in Devanagari.

## Rules
- Root verses only, not the commentaries.
- Record what is printed: misprints, spacing and sandhi kept as printed; misprints noted with "sic".
- Unclear letters marked `[?]` with a note in `uncertain`.
- Files `passA/vol8.json` and `passA/vol9.json` saved after every verse; commit every 5 verses.

## Log
