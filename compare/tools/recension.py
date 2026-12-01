#!/usr/bin/env python3
"""compare/tools/recension.py: compare the two 1918 printings of the root verses (vol. VIII and vol. IX) half-verse by
half-verse, using ONLY the established transcriptions in established/ (no other edition or e-text).
Writes release/recension_vol8_vol9.tsv (machine-readable) and release/RECENSION.md (plain language).
Run from the repository root: python3 compare/tools/recension.py"""
import csv, json, re, sys, difflib, unicodedata
TSV = 'release/recension_vol8_vol9.tsv'; MD = 'release/RECENSION.md'
def load(vol):
    recs = json.load(open(f'established/{vol}.json', encoding='utf-8'))
    iast = dict(l.rstrip('\n').split('\t', 1) for l in open(f'established/{vol}_iast.txt', encoding='utf-8'))
    for r in recs:
        r['iast'] = iast[str(r['n'])].replace('-', '').replace('*', '')  # join line-break hyphens; drop footnote marks
        if vol == 'vol9' and any('(for १५४)' in x for x in r.get('notes') or []): r['n_print_vol9'] = f"{r['n']} [printed ५४]"
    return recs
def halves(rs):
    out = []
    for r in rs:
        t = r.get('iast') or r.get('deva') or ''
        t = re.sub(r'(śrī)?(bhairav[īa]|devy?) uvāca', ' ', t)
        parts = [' '.join(h.split()) for h in re.split(r'\|\|?\s*\d*\s*\|?\|?|\|', t)]
        parts = [' '.join(re.sub(r'(?<![a-zāīūṛṝḷṃḥṅñṭḍṇśṣ])\d+(?![a-zāīūṛṝḷṃḥṅñṭḍṇśṣ])', ' ', h).split()) for h in parts]   # verse numbers printed without daṇḍas
        parts = [h for h in parts if len(h) > 12]
        if len(parts) == 1 and len(parts[0]) > 60:   # a full śloka printed without its mid-verse daṇḍa: split at the word nearest the middle
            w = parts[0].split(); mid = min(range(1, len(w)), key=lambda i: abs(len(' '.join(w[:i])) - len(parts[0]) / 2))
            parts = [' '.join(w[:mid]), ' '.join(w[mid:])]
        num = r.get('n_print_vol9') or r.get('n_print') or r.get('n')
        for h in parts: out.append((num, h))
    return out
def key(s): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
A = halves(load('vol8')); B = halves(load('vol9'))
sm = difflib.SequenceMatcher(None, [key(h)[:14] for _, h in A], [key(h)[:14] for _, h in B], autojunk=False)
out = open(TSV, 'w', encoding='utf-8'); out.write('kind\tvol8_verse\tvol9_verse\tvol8_text\tvol9_text\tdiff\n')
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        for a, b in zip(A[i1:i2], B[j1:j2]):
            if a[1] != b[1]:
                wa, wb = a[1].split(), b[1].split()
                d = [f"{' '.join(wa[x1:x2])}→{' '.join(wb[y1:y2])}" for o, x1, x2, y1, y2 in difflib.SequenceMatcher(None, wa, wb).get_opcodes() if o != 'equal']
                out.write(f"variant\t{a[0]}\t{b[0]}\t{a[1]}\t{b[1]}\t{'; '.join(d)}\n")
    else:
        used = set()
        for a in A[i1:i2]:
            best = max(((difflib.SequenceMatcher(None, key(a[1]), key(b[1])).ratio(), j) for j, b in enumerate(B[j1:j2]) if j not in used), default=(0, None))
            if best[0] >= 0.6:
                used.add(best[1]); b = B[j1 + best[1]]; wa, wb = a[1].split(), b[1].split()
                d = [f"{' '.join(wa[x1:x2])}→{' '.join(wb[y1:y2])}" for o, x1, x2, y1, y2 in difflib.SequenceMatcher(None, wa, wb).get_opcodes() if o != 'equal']
                out.write(f"variant\t{a[0]}\t{b[0]}\t{a[1]}\t{b[1]}\t{'; '.join(d)}\n")
            else: out.write(f"vol8_only\t{a[0]}\t\t{a[1]}\t\t\n")
        for j, b in enumerate(B[j1:j2]):
            if j not in used: out.write(f"vol9_only\t\t{b[0]}\t\t{b[1]}\t\n")
print('vol8 halves', len(A), 'vol9 halves', len(B))
out.close()
rows = list(csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t'))
# Misprints kept as printed (sic), as recorded in the notes of established/vol8.json and vol9.json: printed IAST form ->
# the form the note expects. Used only to sort the differences below; the texts themselves keep the printed forms.
SIC8 = {'bhrūmedād': 'bhrūbhedād', 'yugapan': 'yugapat', 'pṛthagabhavet': 'pṛthagbhavet', 'vimīṣikāḥ': 'vibhīṣikāḥ'}
SIC9 = {'kālāṃgninā': 'kālāgninā', 'dhyeyabhāgabhavet': 'dhyeyabhāgbhavet', 'nimilyādau': 'nimīlyādau', 'pṛthagabhavet': 'pṛthagbhavet',
        'nasti': 'nāsti', 'bhakyudrekād': 'bhaktyudrekād'}
def fix(t, table):
    for a, b in table.items(): t = t.replace(a, b)
    return t
def ortho(t):   # word spacing, punctuation and nasal spelling removed; the avagraha (') is KEPT: it changes the sense
    t = re.sub(r'[ṅñṇnm](?=[kgcjṭḍtdpb])', 'ṃ', t)
    t = t.replace('b', 'v')   # b/v printed interchangeably
    return re.sub(r"[^a-zāīūṛṝḷṃḥṅñṭḍṇśṣ']", '', t)
def boundary_sandhi(x, y):
    """True when the two readings differ only by sandhi at one word boundary (śaktiḥ vyatiriktā / śaktirvyatiriktā,
    syāt śaivī / syācchaivī): a single change of at most 3 letters, consonants, ḥ or ṃ only, next to a space."""
    if not x.strip() or not y.strip(): return False
    def strip(t):
        out, cuts = '', set()
        for ch in t:
            if ch == ' ': cuts.add(len(out))
            else: out += ch
        return ortho(out), cuts
    a, ca = strip(x); b, cb = strip(y)
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != 'equal']
    if not ops: return True
    CONS = set('kgṅcjñṭḍṇtdnpbmyrlvśṣshḥṃ')
    if len(ops) != 1: return False
    op, i1, i2, j1, j2 = ops[0]
    if op in ('insert', 'delete'):   # one consonant added at a word end (anucaran tiṣṭhan / anucaraṃs tiṣṭhan)
        added = b[j1:j2] if op == 'insert' else a[i1:i2]
        return len(added) == 1 and added in 'sśṣ' and (i1 in ca or j1 in cb)   # a sibilant inserted at the boundary (8.3.7)
    if op != 'replace' or max(i2 - i1, j2 - j1) > 3 or abs((i2 - i1) - (j2 - j1)) > 1 or not (set(a[i1:i2]) <= CONS and set(b[j1:j2]) <= CONS): return False
    # the change must take in the LAST letter of a word in the reading that has the word space (sandhi alters a word's end)
    return any(i1 <= c - 1 < i2 for c in ca) or any(j1 <= c - 1 < j2 for c in cb)
def segs(r):
    out = []
    for seg in r['diff'].split('; '):
        x, _, y = seg.partition('→')
        if ortho(x) == ortho(y): k = 'spacing'
        elif boundary_sandhi(x, y): k = 'spacing'
        elif any(m in x for m in SIC8) or any(m in y for m in SIC9):
            if ortho(fix(x, SIC8)) == ortho(fix(y, SIC9)): k = 'sic'
            else: k = 'reading'; seg += ' (this line also contains a misprint kept as printed)'
        else: k = 'reading'
        out.append((k, seg))
    return out
for r in rows:
    if r['kind'] == 'variant':
        ks = [k for k, _ in segs(r)]
        r['class'] = 'reading' if 'reading' in ks else 'sic' if 'sic' in ks else 'spacing'
v8 = [r for r in rows if r['kind'] == 'vol8_only']; v9 = [r for r in rows if r['kind'] == 'vol9_only']; var = [r for r in rows if r['kind'] == 'variant']
def joined(r):
    rs = [sg for k, sg in segs(r) if k == 'reading']
    ins = {sg[1:] for sg in rs if sg.startswith('→')}; dele = {sg[:-1] for sg in rs if sg.endswith('→')}
    moved = ins & dele
    rs = [sg for sg in rs if sg[1:] not in moved and sg[:-1] not in moved] + [f"'{w}' in a different place" for w in sorted(moved)]
    if any(sg.startswith('→') or (sg.endswith('→') and '(' not in sg) for sg in rs):   # a bare insertion or deletion: show both half-verses
        tag = ' (this line also contains a misprint kept as printed)' if any('misprint kept as printed' in sg for sg in rs) else ''
        return f"VIII {r['vol8_text']} → IX {r['vol9_text']}{tag}"
    return '; '.join(rs)
vR = [(r, joined(r)) for r in var if any(k == 'reading' for k, _ in segs(r))]; vS = [(r, sg) for r in var for k, sg in segs(r) if k == 'spacing']; vM = [(r, sg) for r in var for k, sg in segs(r) if k == 'sic']
with open(TSV, 'w', encoding='utf-8') as w:
    w.write('kind\tclass\tvol8_verse\tvol9_verse\tvol8_text\tvol9_text\tdiff\n')
    for r in rows: w.write('\t'.join([r['kind'], r.get('class', ''), r['vol8_verse'], r['vol9_verse'], r['vol8_text'], r['vol9_text'], r['diff']]) + '\n')
o = ['# Recension notes: the two 1918 printings compared', '',
     'The 1918 Kashmir Series prints the Vijñānabhairava twice: as a root text in volume VIII and as the root of Ānandabhaṭṭa\'s Kaumudī commentary in volume IX. '
     'This file compares OUR transcriptions of the two printings, half-verse by half-verse (script: compare/tools/recension.py). It uses no other edition or e-text.', '',
     '## Half-verses printed in only one volume', '',
     'Printed in volume VIII but not in volume IX. The editor\'s footnotes in volume IX say that such lines are found in the root text used by the Uddyota (spelled उद्योत in the footnotes), the commentary printed in volume VIII (begun by Kṣemarāja and continued by Śivopādhyāya; the footnote on scan p. 200 adds that these lines were commented on by Śivopādhyāya, and that the editor infers that the middle four quarter-verses are probably superfluous, as a repetition, and so absent from the text of volume IX) (for example scan p. 200, printed p. 19: इत्यादिपाठः पद्यद्वयात्मा उद्योते मूलेऽस्ति, "this reading, of two verses, is in the root text of the Uddyota"; also scan pp. 215 and 225, marked उ० मू०):', '']
for r in v8: o.append(f"- VIII {r['vol8_verse']}: {r['vol8_text']}")
o += ['', 'Printed in volume IX but not in volume VIII:', '']
for r in v9: o.append(f"- IX {r['vol9_verse'] or '(unnumbered)'}: {r['vol9_text']}")
o += ['', 'Where the same half-verse appears in both lists (for example VIII 65 and IX 63, which differ only in the misprint yugapan- kept in VIII), it is printed in a different position in the two volumes.', '',
      f'## Readings that differ between the two printings ({len(vR)} half-verses)', '',
      'Each line gives the volume VIII verse number, then the differing words: volume VIII reading → volume IX reading. Differences of spacing, punctuation and spelling only, and misprints kept as printed, are listed separately below.', '']
for r, sg in vR: o.append(f"- VIII {r['vol8_verse']}: {sg}")
o += ['', f'## Misprints kept as printed (sic) ({len(vM)} places)', '', 'The difference comes from a misprint in one volume, kept as printed and noted in established/ (see the note on that verse).', '']
for r, sg in vM: o.append(f"- VIII {r['vol8_verse']} / IX {r['vol9_verse']}: {sg}")
o += ['', f'## Spacing, punctuation and spelling only ({len(vS)} places)', '', 'Word division, punctuation, sandhi at a word boundary (śaktiḥ vyatiriktā / śaktirvyatiriktā), b for v, or the spelling of a nasal before a consonant (kiñcid / kiṃcid); the words are otherwise the same. Word division can still change the sense (VIII 68, below).', '']
for r, sg in vS: o.append(f"- VIII {r['vol8_verse']}: {sg}")
o += ['', '## Readings that change the sense', '',
      '- VIII 38: VIII anāhate pātrakarṇe, "[in the sound] unstruck, whose receptacle is the ear"; IX anāhate \'pātrakarṇe (apātrakarṇe), "... whose receptacle is not the ear", that is, not heard by the ear (the avagraha).',
      '- VIII 48: VIII "the skin-division as a wall"; IX "the division of directions as a mere wall".',
      '- VIII 68: VIII smarānandena yujyate, "is joined to the bliss of Smara (love)"; IX smarānande na yujyate, "is not joined to the bliss of Smara" (the same letters divided differently; listed above under spacing because only the word division differs).',
      '- VIII 71: VIII dṛṣṭe vā bāndhave cirāt, "or when a kinsman is seen after a long time"; IX bāndhave \'cirāt, with acirāt "quickly", which goes with what follows ("... quickly one becomes absorbed in it").',
      '- VIII 111: VIII śarīreṇa, spinning round "with the body"; IX śarīrāṇi, wandering "through bodies" (the Kaumudī explains it as many births).',
      '- VIII 123: VIII yā smṛtā śuddhiḥ sā \'śuddhiḥ śaṃbhudarśane, "what the half-knowing call purity is impurity in the view of Śambhu"; IX sā śuddhiḥ, "... is purity" (the avagraha); VIII ends sukhī bhavet, IX śivo bhavet.',
      '- VIII 156: both read prāṇasyānte sudurlabhaḥ; IX adds the line naming the mantra haṃsa.', '']
open(MD, 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('vol8_only', len(v8), 'vol9_only', len(v9), 'variants', len(var), 'readings', len(vR), 'sic', len(vM), 'spacing', len(vS))
