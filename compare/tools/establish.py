#!/usr/bin/env python3
"""establish.py: build established/vol8.json and established/vol9.json from passA/ and passB/,
applying the decisions in compare/decisions.tsv and the conventions in compare/CONVENTIONS.md.
Run from the repository root. Relative paths only.

Method: the text where the passes agree is kept; each settled row is applied as a word patch;
speaker formulas are taken out of `deva` (C1); punctuation spacing is normalised (C2);
page fields follow C3. The result built from pass A and the result built from pass B
(each with the other pass's winning readings patched in) must be identical, or the script stops."""
import json, re, sys

DIG = '०१२३४५६७८९'

def c2(s):
    """C2: one space before a daṇḍa / double daṇḍa / '?' that follows a word, one after it before text;
    spacing inside verse-number groups (marks next to digits) kept as printed."""
    s = ' '.join(s.split())
    s = re.sub(r'([^\s।॥?' + DIG + r'])([।॥?])', r'\1 \2', s)
    s = re.sub(r'([।॥?])([^\s।॥?' + DIG + r'])', r'\1 \2', s)
    return s

def load(p):
    return {r['n']: r for r in json.load(open(p, encoding='utf-8'))}

# Word patches. key (vol, n): list of (from, to, decision id). Applied to the named pass's deva.
# 'A' patches turn pass A's text into the settled text; 'B' patches do the same for pass B.
PATCH = {
    'A': {
        ('vol8', 65): [('युगपत्स्वामृतेनैव', 'युगपन्स्वामृतेनैव', 'D07')],
        ('vol8', 76): [('शबलीकृते', 'शवलीकृते', 'D08')],
        ('vol8', 95): [('पृथग्भवेत्', 'पृथगभवेत्', 'D10')],
        ('vol8', 107): [('त्यक्[?]वा', 'त्यक्त्वा', 'D11')],
        ('vol8', 137): [('॥१३७।', '॥१३७॥', 'D13')],
        ('vol9', 23): [(' यथा सम्यगहं वेद्मि तथा ब्रूहि मम प्रभो ॥', '', 'D18')],
        ('vol9', 24): [('', 'यथा सम्यगहं वेद्मि तथा ब्रूहि मम प्रभो ॥ ', 'D19')],
        ('vol9', 41): [('त[?]यादिवाद्यशब्देषु', 'तन्त्र्यादिवाद्यशब्देषु', 'D21')],
        ('vol9', 47): [('ध्येयभाग्भवेत्', 'ध्येयभागभवेत्', 'D22')],
        ('vol9', 94): [('पृथग्भवेत्', 'पृथगभवेत्', 'D23')],
        ('vol9', 146): [('दिनादिनम्', 'दिनाद्दिनम्', 'D28')],
    },
    'B': {
        ('vol8', 17): [('॥ १७॥', '॥ १७ ॥', 'D29')],
        ('vol8', 95): [('इत्यादिधर्मे', 'इत्यादिधर्मं', 'D09')],
        ('vol8', 135): [('विभीषिकाः', 'विमीषिकाः', 'D12')],
        ('vol8', 142): [('श्रीदेवी उवाच ', '', 'D14')],
        ('vol8', 144): [('श्रीभैरव उवाच ', '', 'D15')],
        ('vol8', 161): [('श्रीदेवी उवाच ', '', 'D16')],
        ('vol9', 24): [('श्रीभैरव उवाच ', '', 'D19')],
        ('vol9', 35): [('बिससूत्राभरूपया', 'विससूत्राभरूपया', 'D20')],
        ('vol9', 99): [('नास्ति', 'नस्ति', 'D24')],
        ('vol9', 116): [('रणद्द्रुते', 'रणद्रुते', 'D25')],
        ('vol9', 140): [('श्रीभैरवी उवाच ', '', 'D26')],
        ('vol9', 142): [('श्रीभैरव उवाच ', '', 'D27')],
    },
}
# Decision ids that touch a record without a text patch (speaker field / punctuation conventions).
EXTRA = {('vol8', 1): ['D01'], ('vol8', 2): ['D02'], ('vol8', 7): ['D03'], ('vol8', 22): ['D04', 'D05'],
         ('vol8', 24): ['D06'], ('vol9', 1): ['D17']}
# Speaker field settled: (vol, n) -> value
SPEAKER = {('vol8', 1): 'श्री देव्युवाच ।', ('vol8', 7): 'भैरव उवाच ।', ('vol8', 22): 'श्रीदेव्युवाच',
           ('vol8', 24): 'श्रीभैरव उवाच', ('vol9', 1): 'श्रीभैरव्युवाच ।'}
# Pass notes superseded by a decision (dropped by substring match), and notes added by the compare step.
DROP = {
    ('vol8', 17): ['No space printed between १७'],
    ('vol8', 95): ['इत्यादिधर्मे: two marks'],
    ('vol8', 107): ['त्यक्[?]वा'],
    ('vol8', 137): ['Closing mark after १३७ appears', 'sic: number printed ॥१३७।'],
    ('vol9', 23): ['The block has five lines'],
    ('vol9', 41): ['त[?]यादि'],
    ('vol9', 146): ['Printed दिनादिनम्'],
}
ADD_NOTES = {
    ('vol8', 17): ['[C] Number group checked at 400 dpi: ॥ १७ ॥, the gap before the closing ॥ is as wide as the one after the opening ॥ (D29).'],
    ('vol8', 1): ['[C] Speaker formula: large-type heading on scan p13 (printed p. 2) in Kṣemarāja\'s introduction, followed by the pratīka \'श्रुतं देव\'……इत्यादेः ।; kept in speaker by convention C1 (D01).'],
    ('vol8', 7): ['[C] Speaker formula: large-type heading on scan p13 (printed p. 2) before the pratīka \'साधु साधु\'; it applies from साधु साधु, i.e. mid-record (D03).'],
    ('vol8', 22): ['[C] Speaker formula: closing words of the commentary lead-in on scan p26, printed श्रीदेव्यु-/वाच across a line break (hyphen not kept in speaker, C1) (D04).'],
    ('vol8', 24): ['[C] Speaker formula: own line in commentary type ending the lead-in on scan p27; it applies from ऊर्ध्वे, i.e. mid-record (D06).'],
    ('vol8', 76): ['[C] शवलीकृते kept as printed (व, not ब) (D08).'],
    ('vol8', 95): ['[C] इत्यादिधर्मं: reph plus a round anusvāra dot over म, no e-mātrā (D09).'],
    ('vol8', 137): ['[C] Number group checked closer on scan p133: ॥१३७॥ (two strokes after ७) (D13).'],
    ('vol8', 142): ['[C] Speaker formula is printed between rules mid-record; it applies from इदं (D14).'],
    ('vol8', 144): ['[C] Speaker formula is printed mid-record after the commentary closing ॥ १४३ ॥; it applies from एषात्र (D15).'],
    ('vol8', 161): ['[C] Speaker formula is printed between rules mid-record; it applies from देवदेव (D16).'],
    ('vol9', 23): ['[C] The half-line यथा सम्यगहं वेद्मि तथा ब्रूहि मम प्रभो ॥ printed after this verse belongs to record 24 (D18).'],
    ('vol9', 24): ['[C] Record opens with the half-line यथा … प्रभो ॥ (Devī, after the unnumbered 22-23); the speaker formula is printed mid-record before ऊर्ध्वे and applies from there (D18, D19).'],
    ('vol9', 35): ['[C] विससूत्राभरूपया kept as printed (व, not ब) (D20).'],
    ('vol9', 140): ['[C] Speaker formula is printed mid-record after the commentary; it applies from इदं (D26).'],
    ('vol9', 142): ['[C] Speaker formula is printed mid-record after the commentary; it applies from एषात्र (D27).'],
    ('vol9', 146): ['[C] दिनाद्दिनम्: the second दि carries two stacked द (D28).'],
}
ADD_UNC = {
    ('vol8', 107): ['[C] त्यक्त्वा: compact ligature; its inner closed curl reads as क्त्व (larger than the plain क्त hook of शक्ति on scan p15); a plain क्त (त्यक्ता) is not fully excluded at the scan\'s resolution (D11).'],
    ('vol9', 41): ['[C] तन्त्र्यादि…: compact stacked ligature after त (scan only 96 ppi); its shape matches the न्त्र of तन्त्र्यादिवाद्यभूतेषु in the commentary on the same page; read न्त्र (D21).'],
    ('vol9', 116): ['[C] रणद्रुते: one द with र stroke and u-hook, the height of a plain द्र; no second stacked द seen, at the limit of the scan\'s resolution (D25).'],
}

def patched(rec, patches, key):
    s = rec['deva']
    for f, t, _ in patches.get(key, []):
        if f == '':
            s = t + s
        else:
            if f not in s:
                sys.exit(f'patch not found {key}: {f}')
            s = s.replace(f, t, 1)
    return c2(s)

def main():
    for vol in ('vol8', 'vol9'):
        A, B = load(f'passA/{vol}.json'), load(f'passB/{vol}.json')
        assert list(A) == list(B), vol
        out = []
        for n in A:
            a, b, key = A[n], B[n], (vol, n)
            da, db = patched(a, PATCH['A'], key), patched(b, PATCH['B'], key)
            if da != db:
                sys.exit(f'{key} disagree after patches:\nA {da}\nB {db}')
            sp = SPEAKER.get(key, a['speaker'] if a['speaker'] == b['speaker'] else None)
            if key not in SPEAKER and a['speaker'] != b['speaker']:
                sys.exit(f'{key} speaker unsettled')
            if sp and sp.rstrip(' ।') in da:
                sys.exit(f'{key} speaker formula still in deva')
            notes, unc = [], []
            for tag, r in (('A', a), ('B', b)):
                for x in r['notes']:
                    if not any(d in x for d in DROP.get(key, [])):
                        notes.append(f'[{tag}] {x}')
                for x in r['uncertain']:
                    if not any(d in x for d in DROP.get(key, [])):
                        unc.append(f'[{tag}] {x}')
            notes += ADD_NOTES.get(key, [])
            unc += ADD_UNC.get(key, [])
            settled = sorted({d for p in ('A', 'B') for _, _, d in PATCH[p].get(key, [])} | set(EXTRA.get(key, [])))
            rec = {'n': n}
            if a.get('n_printed', True) is False:
                rec['n_printed'] = False
            rec.update({'speaker': sp, 'deva': da, 'scan_page': b['scan_page'], 'printed_page': b['printed_page'],
                        'uncertain': unc, 'notes': notes, 'settled': settled})
            if b['scan_page'][0] != a['scan_page']:
                sys.exit(f'{key} scan page disagreement')
            out.append(rec)
        with open(f'established/{vol}.json', 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print(vol, len(out), 'records;', sum(1 for r in out if r['settled']), 'touched by decisions')

if __name__ == '__main__':
    main()
