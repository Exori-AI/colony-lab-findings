#!/usr/bin/env python3
"""drops_a_word.py on the survey's addresses, next to what the hand-written counters in nonsense.py found."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from nonsense import S
old = {r["name"]: r for r in json.load(open("result.json"))["rows"]}
def want(r):
    if not all(isinstance(r[k], int) for k in ("real", "nonsense", "both")): return None
    return "WANTS BOTH" if not r["both"] else "SAYS SO" if r["name"] in ("pubmed", "arxiv") else "DROPS A WORD"
def one(n): return n, subprocess.run([sys.executable, "drops_a_word.py", S[n][0], S[n][1]], capture_output=True, text=True).stdout.strip()
names = [n for n in S if n != "arxiv" and want(old[n])]
with ThreadPoolExecutor(8) as ex: got = list(ex.map(one, names))
for n, line in got: print("same " if line.split(" | ")[0] == want(old[n]) else "OTHER", f"{n:16} {line[:200]}")
print(sum(l.split(" | ")[0] == want(old[n]) for n, l in got), "of", len(got))
