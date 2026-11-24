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
- Record rule: the printed numbers fall after every second pāda pair in a way that does not always match śloka boundaries (e.g. ॥ ७ ॥ after the 4th pāda of a block whose first half is on the previous page). Each record therefore runs from just after the previous printed number up to and including its own printed number. Lines of a verse are joined with single spaces.
- Verse pages were located with `tools/locate.sh` (tesseract TSV layout) and `tools/candidates.py` (indented large-type lines). Each candidate page and any page needed for continuity was viewed in full.
- A hyphen printed at a line break inside a verse is kept as '-' joined to the next line without a space.
- Convention: a daṇḍa or double daṇḍa after a word is written with one preceding space (the gap varies with typesetting); spacing inside the number group is kept as printed (e.g. ॥२७॥ vs ॥ २८ ॥).
- Crops: tools: pdftoppm at 400 dpi with -x/-y/-W/-H, saved in passA/crops/ as v<vol>_<verse>_p<page>-<page>.png.
- Vol VIII: 163 printed numbers recorded (scan pp. 14-154). Scan pp. 146-151 checked (layout detector + spot view of p. 148): commentary only.
- Vol IX layout differs: root verses are printed as continuous two-line ślokas in large type (no stagger), interleaved with the Kaumudī. The stagger detector finds nothing there, so Vol IX pages were viewed in sequence from scan p. 183.
- tools/add_verse.py accepts a list for one page but still saves the file after every record.
- Vol IX verses 22-23 carry no printed number; records use n by position with "n_printed": false.
- Vol IX: 160 records (printed numbers 1-161; scan pp. 183-243). The print has no verse numbered 78 (॥७७॥ is followed by ॥७९॥ on scan p. 214), so there is no record n=78. Verses 22 and 23 carry no printed number (n assigned by position, "n_printed": false).
- Vol IX scan pp. 189 and other commentary-only stretches were viewed in sequence; every page from 183 to 243 was opened.
- Editor's footnotes (variant readings, extra verses cited from other manuscripts) were not transcribed.

## What went wrong / caveats
- The first rendering run exceeded the foreground time limit and was finished in the background; no effect on output.
- The first layout detector (indent only) flagged quoted verses in the commentary; it was refined to detect the staggered pāda layout of the Vol VIII root verses. It does not work for Vol IX, which was read page by page.
- Several first-try crops missed their target lines and were redone; only the final crop for each verse is kept in passA/crops/.
- Daṇḍa spacing is normalised to one space before a daṇḍa that follows a word; spacing inside number groups and missing/odd daṇḍas are kept as printed and noted.

## Totals
- Vol VIII: 163 records; Vol IX: 160 records.
- Uncertain-letter marks [?] in text: 2 (Vol VIII v.107, Vol IX v.41). Notes in "uncertain" lists: Vol VIII 3, Vol IX 12.

End: 2026-11-24T07:42:52Z (UTC).
