# Vijñānabhairava: the 1918 Kashmir Series print, transcribed letter by letter from the page images

**Version 0.9: public review draft.** Corrections are welcome (see "Report a correction" below). Version 1.0 follows an independent human proofreading.

**Series:** one of the Akṣara Editions, Sanskrit texts transcribed letter by letter from public-domain prints: https://github.com/CorySvensson/sanskrit-akshara-editions

> न जायते म्रियते वा विपश्चिन् नायं कुतश्चिन् न बभूव कश्चित् ।\
> अजो नित्यः शाश्वतोऽयं पुराणो न हन्यते हन्यमाने शरीरे ॥
>
> na jāyate mriyate vā vipaścin nāyaṃ kutaścin na babhūva kaścit |\
> ajo nityaḥ śāśvato 'yaṃ purāṇo na hanyate hanyamāne śarīre ||
>
> *The knowing self is not born and does not die. It came from nowhere and became no one. Unborn, eternal, everlasting, ancient, it is not slain when the body is slain.*

> *These editions are dedicated to Śiva and Śakti, who answered me in a time of need when all I had to offer was a plea for help. To the sages who first taught these words, the gurus who passed them on, the scribes who copied them leaf by leaf, and the families, temples and libraries who kept them safe over the centuries, so that we may read them today. To my family, who gave me the time and space to do this work. And to those who have passed from this life into the next: not lost, only gone on ahead.*
>
> *May all who read them find the same grace.*

**By:** Cory Svensson, computer engineer and independent researcher. Contact: C.J.Svensson@proton.me. ORCID: https://orcid.org/0009-0007-1628-6065.

## What this is
A letter-by-letter transcription of the root verses of the Vijñānabhairava as they are printed in the two 1918 volumes of the Kashmir Series of Texts and Studies (vol. VIII, with the commentaries of Kṣemarāja and Śivopādhyāya; vol. IX, with Ānandabhaṭṭa's Kaumudī; Srinagar, printed at Bombay, 1918), edited by Mukunda Rāma Śāstrī (1860-1921, per the Deutsche Nationalbibliothek authority record GND 1130592227; the title page spells the name Mukunda Rāma Shāstrī). The print is in the public domain.

It records what is printed: where the print has a misprint, we keep it, mark it *sic* in the notes, and say what the expected form would be. It is not a translation and not a critical edition.

The git history of this repository is part of the evidence: every transcription step was committed as it was made (rules in `PROTOCOL.md`, fixed before the first transcription commit).

## Files
- `release/`: the established text of each volume in Devanagari and in IAST (plain text, one verse per line; a speaker line stands before its verse, or between the half-verses where the speaker changes inside the verse), and `RECENSION.md` with its table `recension_vol8_vol9.tsv`: where the two 1918 printings differ (half-verses printed in only one volume, and differing readings), computed from our two transcriptions only. Hyphens: hyphens at line ends inside a verse are kept as printed, so a word search may need to ignore '-'.
  In VIII 1, 7, 22 and 24 the speaker formula is printed outside the root block (in Kṣemarāja's introduction for 1 and 7, in the commentary for 22 and 24); it is given as the speaker line by convention (compare/CONVENTIONS.md, C1).
- `established/vol8.json`, `established/vol9.json`: every verse with its scan page, printed page, notes, *sic* flags and the decisions that settled it; `*_iast.txt` the same text in IAST.
- `passA/`, `passB/`: the two independent transcriptions, each with its method and the page crops it used.
- `compare/`: the machine comparison of the two passes (`differences.tsv`), every difference settled from the page image (`decisions.tsv`, crops in `compare/crops/`), the conventions (`CONVENTIONS.md`), a second check against an earlier, separately made establishment and against outside e-texts used only as pointers (`CROSSCHECK.md`, `crosscheck_decisions.tsv`), and the scripts (`compare/tools/`).
- `source/SHA256.txt`: the fingerprint of the scan used. The scan itself is not stored here; download it from the Internet Archive.

## How to check any verse yourself
1. Download the scan from the Internet Archive (item `SP10920VijnanaBhairavaKSTS8And9`) and compare its SHA-256 with `source/SHA256.txt`.
2. Look up the verse in `established/*.json`; open the scan page given in `scan_page` and read it against our text.
3. To rebuild everything from the two passes, run from the repository root, in order: `python3 compare/tools/establish.py`, `python3 compare/tools/apply_crosscheck.py`, `python3 compare/tools/deva2iast.py`, `python3 compare/tools/export_text.py`, `python3 compare/tools/recension.py`. The result is identical to the committed files.

## Limits
- Both transcription passes were made by the same AI system (Claude, an Anthropic model), run as two separate sessions without access to each other's output, under the author's direction. Independence is procedural, not two different people: an outside human proofreader is the condition for version 1.0.
- The cross-checks (`CROSSCHECK.md`) found five places where both passes had made the same error (three misprints silently "corrected", one dropped dot, one vowel stroke). They are fixed, with crops. It shows why the human proofreading matters.
- Commentaries are not transcribed in this release.
- Third-party e-text readings are not reproduced (their licences); only our own decisions are recorded.

## Report a correction
Give the volume, verse number and scan page, and what the page shows. Every accepted correction is listed in `CHANGELOG.md` with its evidence, and the old version remains in the history.

## Licence and citation
Transcription, notes and audit files: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`. The 1918 print itself is public domain.

**How to credit** (the attribution requested under CC BY 4.0): "Transcription: Cory Svensson, Akṣara Editions (https://github.com/CorySvensson/vijnanabhairava-1918), CC BY 4.0". How to cite in scholarship: `CITATION.cff`.
