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
v8 = [r for r in rows if r['kind'] == 'vol8_only']; v9 = [r for r in rows if r['kind'] == 'vol9_only']; var = [r for r in rows if r['kind'] == 'variant']
o = ['# Recension notes: the two 1918 printings compared', '',
     'The 1918 Kashmir Series prints the Vijñānabhairava twice: as a root text in volume VIII and as the root of Ānandabhaṭṭa\'s Kaumudī commentary in volume IX. '
     'This file compares OUR transcriptions of the two printings, half-verse by half-verse (script: compare/tools/recension.py). It uses no other edition or e-text.', '',
     '## Half-verses printed in only one volume', '',
     'Printed in volume VIII but not in volume IX (the Kaumudī\'s commentary itself remarks that these lines are extra verses found in the root text used by the Udyota commentary):', '']
for r in v8: o.append(f"- VIII {r['vol8_verse']}: {r['vol8_text']}")
o += ['', 'Printed in volume IX but not in volume VIII:', '']
for r in v9: o.append(f"- IX {r['vol9_verse'] or '(unnumbered)'}: {r['vol9_text']}")
o += ['', 'Where the same half-verse appears in both lists (for example verse 65), it is printed in a different position in the two volumes.', '',
      '## Readings that differ between the two printings', '',
      'Each line gives the volume VIII verse number, then the differing words: volume VIII reading → volume IX reading.', '']
for r in var: o.append(f"- VIII {r['vol8_verse']}: {r['diff']}")
o += ['', '## Readings that change the sense', '',
      '- 38: VIII pātrakarṇe; the Kaumudī reads a-pātrakarṇe, "not heard by way of the ear".',
      '- 48: VIII "the skin-division as a wall"; IX "the division of directions as a mere wall".',
      '- 68: VIII smarānandena yujyate, "is joined to the bliss of love"; IX smarānande na yujyate, "is not joined to the bliss of desire" (the same letters divided differently).',
      '- 111: VIII śarīreṇa, spinning round "with the body"; IX śarīrāṇi, wandering "through bodies" (the Kaumudī explains it as many births).',
      '- 156: both read prāṇasyānte sudurlabhaḥ; IX adds the line naming the mantra haṃsa.', '']
open(MD, 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('vol8_only', len(v8), 'vol9_only', len(v9), 'variants', len(var))
