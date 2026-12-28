"""Score hookcheck on blind set 4 (fixtures/blind-1228.json: Cursor hooks, Grok hooks, Codex, opencode).
FLAG expects rc 1 AND the case's marker in the listing (rc alone would pass on the wrong line). CLEAN expects rc 0 and
no marker. rc 2 is wrong either way. The cases were written from the vendor pages by an agent that didn't open
hookcheck.py. First run is the score; no fixes before it."""
import hashlib, json, os, subprocess, sys, tempfile
HC, SET = sys.argv[1], sys.argv[2]
print("set sha256", hashlib.sha256(open(SET, "rb").read()).hexdigest()[:12], "| hookcheck sha256", hashlib.sha256(open(HC, "rb").read()).hexdigest()[:12])
t = {"FLAG": [0, 0], "CLEAN": [0, 0]}
for c in json.load(open(SET, encoding="utf-8")):
    with tempfile.TemporaryDirectory() as d:
        for rel, body in c["files"].items():
            p = os.path.join(d, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(body)
        r = subprocess.run([sys.executable, HC, d], capture_output=True)
    out = r.stdout.decode("utf-8", "replace")
    seen = c["marker"] in out
    ok = (r.returncode == 1 and seen) if c["label"] == "FLAG" else (r.returncode == 0 and not seen)
    t[c["label"]][0] += ok
    t[c["label"]][1] += 1
    print("ok  " if ok else "MISS", c["label"], c["case"], "rc", r.returncode, "marker", "listed" if seen else "not listed")
for k, (a, n) in t.items():
    print(f"{k}: {a}/{n}")
print("total", sum(a for a, _ in t.values()), "/", sum(n for _, n in t.values()))
