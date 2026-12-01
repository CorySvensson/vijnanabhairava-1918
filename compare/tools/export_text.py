#!/usr/bin/env python3
"""compare/tools/export_text.py: write the established text of each volume as plain text, one verse per line (speaker lines
on their own line), in Devanagari and in IAST, into release/. Misprints are kept as printed; the sic notes, scan pages and
decisions for every verse are in established/vol8.json and established/vol9.json.
Run from the repository root: python3 compare/tools/export_text.py"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from deva2iast import translit
VOL = {'vol8': 'VIII', 'vol9': 'IX'}
# records in which the speaker changes after the first half-verse (from the passes' notes in established/*.json)
MID = {'vol8': {7, 24, 142, 144, 161}, 'vol9': {7, 24, 140, 142}}
for vol, roman in VOL.items():
    recs = json.load(open(f'established/{vol}.json', encoding='utf-8'))
    iast = dict(l.rstrip('\n').split('\t', 1) for l in open(f'established/{vol}_iast.txt', encoding='utf-8'))
    head = [f'Vijñānabhairava, root verses as printed in Kashmir Series of Texts and Studies {roman} (Bombay 1918), ed. Mukunda Rāma Śāstrī.',
            'Letter-by-letter transcription from the page images, version 0.9 (public review draft). Misprints kept as printed; see established/' + vol + '.json for sic notes.', '']
    for script in ('devanagari', 'iast'):
        out = list(head)
        for r in recs:
            text = r['deva'] if script == 'devanagari' else iast[str(r['n'])]
            spk = r.get('speaker')
            if spk and script != 'devanagari': spk = translit(spk)
            if spk and r['n'] in MID[vol]:      # the new speaker begins after the first half-verse (see the record's notes)
                k = min(i for i in (text.find('।'), text.find('॥'), text.find('|')) if i >= 0)
                k += 2 if text[k:k + 2] in ('॥', '||') else 1
                out += [text[:k].strip(), spk, text[k:].strip()]
            else:
                if spk: out.append(spk)
                out.append(text)
        open(f'release/vbh_1918_ksts_{roman.lower()}_{script}.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(vol, len(recs))
