#!/usr/bin/env python3
"""deva2iast.py: Devanagari to IAST (standard library only), and writer of established/vol8_iast.txt and vol9_iast.txt.
Run from the repository root: python3 compare/tools/deva2iast.py
Output: one record per line, 'n<TAB>IAST' (deva field only; speaker formulas are not part of deva).
Daṇḍa । -> |, double daṇḍa ॥ -> ||, avagraha ऽ -> ', Devanagari digits -> 0-9; '-', '?' and spaces kept.
Any character outside the table stops the script, so nothing is transliterated silently."""
import json, sys

CONS = {'क': 'k', 'ख': 'kh', 'ग': 'g', 'घ': 'gh', 'ङ': 'ṅ', 'च': 'c', 'छ': 'ch', 'ज': 'j', 'झ': 'jh', 'ञ': 'ñ',
        'ट': 'ṭ', 'ठ': 'ṭh', 'ड': 'ḍ', 'ढ': 'ḍh', 'ण': 'ṇ', 'त': 't', 'थ': 'th', 'द': 'd', 'ध': 'dh', 'न': 'n',
        'प': 'p', 'फ': 'ph', 'ब': 'b', 'भ': 'bh', 'म': 'm', 'य': 'y', 'र': 'r', 'ल': 'l', 'ळ': 'ḻ', 'व': 'v',
        'श': 'ś', 'ष': 'ṣ', 'स': 's', 'ह': 'h'}
VOW = {'अ': 'a', 'आ': 'ā', 'इ': 'i', 'ई': 'ī', 'उ': 'u', 'ऊ': 'ū', 'ऋ': 'ṛ', 'ॠ': 'ṝ', 'ऌ': 'ḷ', 'ॡ': 'ḹ',
       'ए': 'e', 'ऐ': 'ai', 'ओ': 'o', 'औ': 'au'}
MATRA = {'ा': 'ā', 'ि': 'i', 'ी': 'ī', 'ु': 'u', 'ू': 'ū', 'ृ': 'ṛ', 'ॄ': 'ṝ', 'ॢ': 'ḷ', 'ॣ': 'ḹ',
         'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au'}
VIRAMA = '्'
OTHER = {'ं': 'ṃ', 'ः': 'ḥ', 'ँ': 'm̐', 'ऽ': "'", '।': '|', '॥': '||', 'ॐ': 'oṃ',
         ' ': ' ', '-': '-', '?': '?', '*': '*'}
OTHER.update({chr(0x966 + i): str(i) for i in range(10)})
IGNORE = {'‌', '‍'}

def translit(s):
    out, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch in IGNORE:
            i += 1; continue
        if ch in CONS:
            out.append(CONS[ch])
            nxt = s[i + 1] if i + 1 < len(s) else ''
            if nxt == VIRAMA:
                i += 2; continue
            if nxt in MATRA:
                out.append(MATRA[nxt]); i += 2; continue
            out.append('a'); i += 1; continue
        if ch in VOW:
            out.append(VOW[ch])
        elif ch in OTHER:
            out.append(OTHER[ch])
        else:
            raise ValueError(f'untransliterated character {ch!r} (U+{ord(ch):04X}) in: {s}')
        i += 1
    return ''.join(out)

def selftest():
    cases = {'श्रुतं देव': 'śrutaṃ deva', 'संशयः': 'saṃśayaḥ', 'स्ववदन्यशरीरेऽपि': "svavadanyaśarīre'pi",
             'त्रिकभेदमशेषेण': 'trikabhedamaśeṣeṇa', 'ज्ञानं': 'jñānaṃ', '॥ १४२ ॥': '|| 142 ||',
             'दृष्टिर्निवेश्या': 'dṛṣṭirniveśyā', 'तत्त्वानां': 'tattvānāṃ', 'ऊर्ध्वे': 'ūrdhve',
             'कैरुपायैर्मुखं': 'kairupāyairmukhaṃ', 'शंकर': 'śaṃkara', 'ह्यधो': 'hyadho'}
    for d, e in cases.items():
        got = translit(d)
        if got != e:
            sys.exit(f'selftest failed: {d} -> {got}, expected {e}')

def main():
    selftest()
    for vol in ('vol8', 'vol9'):
        recs = json.load(open(f'established/{vol}.json', encoding='utf-8'))
        with open(f'established/{vol}_iast.txt', 'w', encoding='utf-8') as f:
            for r in recs:
                f.write(f"{r['n']}\t{translit(r['deva'])}\n")
        print(vol, len(recs), 'lines')

if __name__ == '__main__':
    main()
