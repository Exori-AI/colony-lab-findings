#!/usr/bin/env python3
"""drops_a_word.py on 24 cases by a writer who saw only its description."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
from drops_a_word import judge
cases = json.load(open(os.path.join(H, "cases.json"))); ok = 0
for c in cases:
    try: got, _, why = judge("penguin", "zzzzqqqxx", *[tuple(a) for a in c["answers"]])
    except Exception as e: got, why = "CRASH", repr(e)
    ok += got == c["want"]
    if got != c["want"]: print(f"MISS {c['name']}: want {c['want']}, got {got} | {why}\n     writer: {c['why']}")
print(f"{ok}/{len(cases)}")
