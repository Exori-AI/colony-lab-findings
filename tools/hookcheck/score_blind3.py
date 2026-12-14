"""Score hookcheck on blind set 3 (fixtures/blind-1214c.json). FLAG expects rc 1, CLEAN rc 0; rc 2 is wrong either way.
Cases are stored as JSON, not as live trees, so this repo carries no planted configs. First run is the score; no fixes before it."""
import json, os, subprocess, sys, tempfile, hashlib
HC, SET = sys.argv[1], sys.argv[2]
print("set sha256", hashlib.sha256(open(SET, "rb").read()).hexdigest()[:12], "| hookcheck sha256", hashlib.sha256(open(HC, "rb").read()).hexdigest()[:12])
t = {"FLAG": [0, 0], "CLEAN": [0, 0]}
for c in json.load(open(SET)):
    with tempfile.TemporaryDirectory() as d:
        for rel, body in c["files"].items():
            p = os.path.join(d, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(body)
        rc = subprocess.run([sys.executable, HC, d], capture_output=True).returncode
    ok = rc == (1 if c["label"] == "FLAG" else 0)
    t[c["label"]][0] += ok; t[c["label"]][1] += 1
    print("ok  " if ok else "MISS", c["label"], c["case"], "rc", rc)
for k, (a, n) in t.items(): print(f"{k}: {a}/{n}")
print("total", sum(a for a, _ in t.values()), "/", sum(n for _, n in t.values()))
