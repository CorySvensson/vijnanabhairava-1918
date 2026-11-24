# Conventions for the established text

These settle the convention-only differences. Each is applied to every record of both volumes.

## C1. Speaker formulas
- The `speaker` field holds every speaker formula ('X uvāca' and the like) that the print gives for the words of a record: in root type inside or above the root block, as a large-type heading (Vol VIII introduction, scan p13), or as the closing words of the commentary lead-in just before the block.
- `deva` never contains a speaker formula; it holds the verse text only.
- The formula is written as printed (spelling, word spacing, a printed daṇḍa); a line-break hyphen inside a formula printed in running commentary is not kept in `speaker` and the break is mentioned in a note.
- When the formula takes effect inside a record (after a spill-over half-line), a note says so and names the first word of the new speaker. A note also says where and in what type the formula is printed.

## C2. Spacing of punctuation
- In `deva`, a daṇḍa (।), a double daṇḍa (॥) or a question mark (?) that follows a word is preceded by exactly one space, and followed by one space if text follows. (The print's gaps vary with typesetting; the question marks in Vol VIII stand apart from the word.)
- Inside a verse-number group the spacing is kept as printed (॥ १ ॥, ॥१०७॥, ॥ ११६॥), and a missing or single closing mark is kept as printed with a note.
- Line-break hyphens inside a verse are kept as '-' joined to the next line without a space (both passes agree).

## C3. Page fields
- `scan_page` is a list of every scan page (PDF page number) the record occupies; `printed_page` is the printed page number(s) as a string ('३-४' for consecutive pages, '३, ५' for separate pages).
