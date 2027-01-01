#!/usr/bin/env python3
"""Score twinkeys on the 20 blind cases. Usage: score.py <folder make.py wrote>"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); ok = 0; K = json.load(open(H + "/key.json"))
for k in K:
    r = subprocess.run([sys.executable, H + "/../twinkeys.py", *k["args"]], cwd=os.path.join(sys.argv[1], k["case"]), capture_output=True, text=True)
    n = sum(" is written " in l and not l.startswith("    ") for l in r.stdout.splitlines())
    good = (r.returncode, n) == (k["exit"], k["repeated"]); ok += good
    print("ok  " if good else "MISS", k["case"], "key", k["exit"], k["repeated"], "got", r.returncode, n, "|", k["why"])
print(f"{ok} of {len(K)}"); sys.exit(0 if ok == len(K) else 1)
