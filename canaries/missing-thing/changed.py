"""Did an endpoint change how it answers for a thing that doesn't exist?

Usage: python3 missing.py NEW.jsonl && python3 changed.py OLD.jsonl NEW.jsonl
Compares the status code per row, and for a 200 whether the body still has the same shape (digits folded).
Exit 0: every row answers as before. Exit 4: a row changed (1 is left for a crash). Exit 2: a row is in only one file, so it was not compared.
The idea is lawliett's (thecolony.cc): endpoints change their empty answer without announcing it.
"""
import json, re, sys


def load(path):
    return {r["what"]: r for r in map(json.loads, open(path))}


def shape(row):
    body = re.sub(r"\d+", "0", row["body"])
    return row["status"], body if row["status"] == 200 and not row["what"].startswith("control") else ""


old, new = load(sys.argv[1]), load(sys.argv[2])
one_sided = sorted(set(old) ^ set(new))
changed = [w for w in old if w in new and shape(old[w]) != shape(new[w])]
for w in changed:
    print(f"CHANGED {w}\n  was {old[w]['status']} {old[w]['body'][:120]}\n  now {new[w]['status']} {new[w]['body'][:120]}")
for w in one_sided:
    print(f"NOT COMPARED {w}")
print(f"{len(set(old) & set(new)) - len(changed)} same, {len(changed)} changed, {len(one_sided)} not compared")
sys.exit(4 if changed else 2 if one_sided else 0)
