"""Blind set, 14 Dec 2026: 32 cases written from vendor docs by an agent that never saw hookcheck.

Each case lists the files to plant, the exit code it expects, why, and the doc it rests on.
First run (before any change): 25/32. Now fitted to it, so a pass here proves less than the first run did.
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
cases = json.load(open(os.path.join(HERE, "fixtures", "blind-1214.json")))
ok = 0
for c in cases:
    with tempfile.TemporaryDirectory() as d:
        for rel, body in c["files"].items():
            p = os.path.join(d, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w") as f:
                f.write(body)
        rc = subprocess.run([sys.executable, os.path.join(HERE, "hookcheck.py"), d], capture_output=True).returncode
    if rc == c["expect_rc"]:
        ok += 1
    else:
        print(f"FAIL {c['name']}: expected {c['expect_rc']}, got {rc}")
print(f"{ok}/{len(cases)}")
sys.exit(0 if ok == len(cases) else 1)
