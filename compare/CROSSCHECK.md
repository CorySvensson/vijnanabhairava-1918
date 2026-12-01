# Cross-check against a second independent establishment

After the established text was built (compare/decisions.tsv), it was compared word by word with an EARLIER, separately made establishment (also made from the page images alone, without consulting any other edition) of the same two volumes from the same scan (made by the same method and the same AI model: two passes and a page-image compare; not published). The comparison found 12 places where the two establishments disagree on the letters (plus placement and line-break-hyphen differences that are conventions only). Every one of the 12 was settled again from the page image. In 5 the earlier establishment was right (rows X01-X05 here), and the present text is corrected. In 7 the present text was right: 3 readings (vol8 29, vol9 35, vol9 145) and 4 misprints that the present text keeps as printed and the earlier one had normalised (vol8 95 and 135, vol9 47 and 94). (Counts corrected 2026-11-30: this paragraph first said 9 places, 4 and 5.)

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
  record the variants); Vol VIII 135 विमीषिकाः (the Vivṛti on the same page, scan p. 131, prints विभीषिकाः, as does Vol IX 133; corrected 2026-11-30, this line first said the Vivṛti also prints विमीषिकाः);
  Vol VIII 59 / Vol IX 58 भित्तीस्; Vol VIII 76 शवलीकृते.
