# Cross-check against a second independent establishment

After the established text was built (compare/decisions.tsv), it was compared word by word with an EARLIER, separately made clean-room establishment of the same two volumes from the same scan (made by the same method: two passes and a page-image compare; not published). The comparison found 9 places where the two establishments disagree on a reading (plus placement and line-break-hyphen differences that are conventions only). Every one of the 9 was settled again from the page image. In 4 the present text was right (vol8 29, vol9 35, vol9 145, and the sic readings kept in vol8 95/135 and vol9 47/94); in 5 the earlier establishment was right (rows X01-X05 here), and the present text is corrected.

What this shows: in X01, X04 and X05 BOTH passes of this repository had silently replaced a misprint with the expected word, and in X02 both had dropped a dot. Two passes made the same way can share the same expectation, so their agreement does not catch it. A second, separate establishment did. This is why version 1.0 still requires an outside human proofreader.

Rows: compare/crosscheck_decisions.tsv (each with its crop in compare/crops_crosscheck/). Applied by compare/tools/apply_crosscheck.py after compare/tools/establish.py; the IAST files are then rewritten by compare/tools/deva2iast.py.
