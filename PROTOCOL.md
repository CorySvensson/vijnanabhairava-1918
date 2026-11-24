# Clean-room transcription protocol (public history from the first commit)

This repository is built so that its ENTIRE git history can be published. Rules, fixed before the first transcription commit:

1. **Inputs.** The only input is `source/ksts8_9.pdf`, the public-domain scan of Kashmir Series of Texts and Studies VIII and IX (1918), Internet Archive item `SP10920VijnanaBhairavaKSTS8And9`; its SHA-256 is in `source/SHA256.txt`. Page images and an OCR layer used ONLY to find pages are generated from it inside this repository by `tools/` scripts. No other edition, e-text, translation, earlier transcription or web page is opened.
2. **Two passes, separated.** `passA/` and `passB/` are made in separate sessions, each without access to the other's files (the second starts only after the first is finished and is given only the scan). Each pass commits every 5 verses.
3. **Nothing private enters history.** Relative paths only; no absolute local paths; no names of other projects; no third-party texts. Author identity on every commit: the author's public name and a non-personal address.
4. **Comparison.** `compare/` diffs the two passes by script and settles every difference from the page image, keeping each image crop and a one-line decision.
5. **Outside check, kept outside.** Any comparison with third-party e-texts is run outside this repository; only our own decisions (verse, scan page, what the page shows) are committed here, never their text.
6. **Disclosure.** The passes are made by an AI model under the author's direction; this is stated in the README. Independence is procedural. Version 1.0 requires an outside human proofreader.
