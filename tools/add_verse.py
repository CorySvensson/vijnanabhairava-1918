#!/usr/bin/env python3
"""Append (or replace by n) one verse record in a pass JSON file.
Usage: python3 tools/add_verse.py passA/vol8.json < record.json
The record is a JSON object; if a record with the same "n" exists it is replaced."""
import json, sys, os
path = sys.argv[1]
rec = json.load(sys.stdin)
data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
data = [r for r in data if r.get("n") != rec.get("n")]
data.append(rec)
data.sort(key=lambda r: (r["n"] if isinstance(r["n"], (int, float)) else 1e9))
tmp = path + ".part"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
    f.write("\n")
os.replace(tmp, path)
print(path, len(data), "records")
