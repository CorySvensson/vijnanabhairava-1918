#!/usr/bin/env python3
"""apply_crosscheck.py: apply compare/crosscheck_decisions.tsv to established/vol8.json and vol9.json (run after establish.py,
then run deva2iast.py). Each row replaces one word in the named record, adds its id to 'settled' and a note. Stops if a word
is not found exactly once. Relative paths only."""
import csv, json
rows = list(csv.DictReader(open('compare/crosscheck_decisions.tsv', encoding='utf-8'), delimiter='\t'))
for vol in ('vol8', 'vol9'):
    recs = json.load(open(f'established/{vol}.json', encoding='utf-8')); by = {r['n']: r for r in recs}
    for x in rows:
        if x['vol'] != vol: continue
        r = by[int(x['n'])]
        if r['deva'].count(x['established_v2']) != 1:
            if r['deva'].count(x['corrected_to']) == 1: continue   # already applied
            raise SystemExit(f"{x['id']}: word not found exactly once in {vol} {x['n']}")
        r['deva'] = r['deva'].replace(x['established_v2'], x['corrected_to'])
        r.setdefault('settled', []).append(x['id'])
        r.setdefault('notes', []).append(f"[X] {x['id']}: {x['page_shows']}")
    json.dump(recs, open(f'established/{vol}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied', len(rows))
