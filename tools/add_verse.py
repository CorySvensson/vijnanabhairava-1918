#!/usr/bin/env python3
"""Append (or replace by n) verse records in a pass JSON file.
Usage: python3 tools/add_verse.py passA/vol8.json < record.json
The input is a JSON object or a list of objects; a record with the same "n" is replaced.
The file is saved after EVERY record."""
import json, sys, os
path = sys.argv[1]
recs = json.load(sys.stdin)
if isinstance(recs, dict):
    recs = [recs]
data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
for rec in recs:
    data = [r for r in data if r.get("n") != rec.get("n")]
    data.append(rec)
    data.sort(key=lambda r: (r["n"] if isinstance(r["n"], (int, float)) else 1e9))
    tmp = path + ".part"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(tmp, path)
print(path, len(data), "records")
