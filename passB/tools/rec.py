#!/usr/bin/env python3
"""Add or replace records in passB/vol<v>.json (keyed by n), keeping the list sorted.
usage (from repository root): python3 passB/tools/rec.py <8|9> < records.json
stdin: one JSON object or a list of objects with fields
n, speaker, deva, scan_page, printed_page, uncertain, notes [, n_printed]."""
import json, os, sys
vol = sys.argv[1]
path = f"passB/vol{vol}.json"
data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
new = json.load(sys.stdin)
if isinstance(new, dict):
    new = [new]
keys = ["n", "speaker", "deva", "scan_page", "printed_page", "uncertain", "notes", "n_printed"]
for r in new:
    r.setdefault("speaker", None); r.setdefault("uncertain", []); r.setdefault("notes", [])
    r = {k: r[k] for k in keys if k in r}
    data = [d for d in data if not (d["n"] == r["n"] and d.get("n_printed", True) == r.get("n_printed", True))]
    data.append(r)
data.sort(key=lambda d: d["n"])
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
    f.write("\n")
print(path, len(data), "records; last n =", data[-1]["n"])
