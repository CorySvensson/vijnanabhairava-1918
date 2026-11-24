# Cross-check against a second independent establishment

After the established text was built (compare/decisions.tsv), it was compared word by word with an EARLIER, separately made clean-room establishment of the same two volumes from the same scan (made by the same method: two passes and a page-image compare; not published). The comparison found 9 places where the two establishments disagree on a reading (plus placement and line-break-hyphen differences that are conventions only). Every one of the 9 was settled again from the page image. In 4 the present text was right (vol8 29, vol9 35, vol9 145, and the sic readings kept in vol8 95/135 and vol9 47/94); in 5 the earlier establishment was right (rows X01-X05 here), and the present text is corrected.

What this shows: in X01, X04 and X05 BOTH passes of this repository had silently replaced a misprint with the expected word, and in X02 both had dropped a dot. Two passes made the same way can share the same expectation, so their agreement does not catch it. A second, separate establishment did. This is why version 1.0 still requires an outside human proofreader.

Rows: compare/crosscheck_decisions.tsv (each with its crop in compare/crops_crosscheck/). Applied by compare/tools/apply_crosscheck.py after compare/tools/establish.py; the IAST files are then rewritten by compare/tools/deva2iast.py.

## Outside pointer check (2026-11-24)

Purpose: use other e-texts ONLY as pointers to places worth re-reading on the page. No reading was taken from them, and their
readings are not reproduced here.

- Vol VIII against an independent public e-text of the root verses: 162 verses aligned; 66 letter-level differences after
  ignoring word spacing and sandhi-final equivalents. Each was (a) a different recension in the e-text (verses 104, 109, 122,
  147, 156), (b) a typing slip in the e-text (verses 13, 28, 34, 39, 55, 57, 59, 60, 73, 74, 82, 115, 116, 120, 121, 151, 161
  and others), or (c) a speaker line or verse-boundary placement. Re-read on the page: 13, 28, 36, 59, 76, 95, 104, 109, 122,
  135, 147, 151.
- Vol IX against an independent e-text of the Kaumudī: 155 raw differences, nearly all variant notes and commentary text
  inside the alignment window. The letter-level ones were re-read on the page: 35, 47, 51, 58, 94, 121, 141, 145.
- Result: 0 corrections. The established text agrees with the page at every pointer.
- Print spellings kept as printed: Vol VIII 95 and Vol IX 94 पृथगभवेत्, Vol IX 47 ध्येयभागभवेत् (the print's own footnotes
  record the variants); Vol VIII 135 विमीषिकाः (also in the Vivṛti on the same page; Vol IX 133 prints विभीषिकाः);
  Vol VIII 59 / Vol IX 58 भित्तीस्; Vol VIII 76 शवलीकृते.
