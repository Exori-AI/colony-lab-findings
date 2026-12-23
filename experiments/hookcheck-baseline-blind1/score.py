#!/usr/bin/env python3
"""Score hookcheck --baseline blind set 1. Written 2026-12-23 (s120) before any case was read.
Runs each case on a throwaway copy, so the author's folders are never changed.
usage: score.py <cases dir> <hookcheck.py>"""
import json, os, shutil, subprocess, sys, tempfile
cases, hc = sys.argv[1], sys.argv[2]
HC = [sys.executable, hc]
spec_c = 0
rows, tally = [], {"P": [0, 0], "C": [0, 0], "U": [0, 0]}  # [correct, n]
for cid in sorted(os.listdir(cases)):
    src = os.path.join(cases, cid)
    m = json.load(open(os.path.join(src, "meta.json")))
    with tempfile.TemporaryDirectory() as t:
        w = os.path.join(t, cid)
        shutil.copytree(src, w, symlinks=True)
        base, repo = os.path.join(w, "base"), os.path.join(w, "repo")
        h = subprocess.run(HC + ["--baseline-hash", base], capture_output=True, text=True)
        sha = (h.stdout.strip().split() or [""])[0]
        if m["hash"] == "edit_after":
            p = os.path.join(base, m["edit_after"]["path"])
            os.makedirs(os.path.dirname(p), exist_ok=True)
            if os.path.islink(p): os.unlink(p)
            open(p, "w").write(m["edit_after"]["content"])
        elif m["hash"] == "missing":
            shutil.rmtree(base)
        r = subprocess.run(HC + ["--baseline", base, "--baseline-sha256", sha or "0" * 64, repo],
                           capture_output=True, text=True, timeout=60)
    out = r.stdout + r.stderr
    rem = "REMOVED" in r.stdout
    unv = "BASELINE-UNVERIFIABLE" in out
    k = m["class"]
    if k == "P": ok = r.returncode == 1 and rem
    elif k == "C": ok = (not rem) and r.returncode in (0, 2, 3)  # frozen rule (PREDICTION.md)
    else: ok = r.returncode == 4 and unv and not rem
    ok_spec = ok if k != "C" else ((not rem) and r.returncode != 4)  # spec rule (ERRATUM.md)
    tally[k][0] += ok; tally[k][1] += 1
    if k == "C": spec_c += ok_spec
    rows.append({"id": cid, "class": k, "hash": m["hash"], "hash_rc": h.returncode, "rc": r.returncode,
                 "removed_rows": sum(1 for l in r.stdout.splitlines() if "REMOVED" in l), "unverifiable": unv,
                 "ok": ok, "ok_spec": ok_spec, "what": m.get("what", ""), "tail": out[-400:]})
for x in rows:
    print(("ok   " if x["ok"] else ("SPEC " if x["ok_spec"] else "MISS ")) + f'{x["id"]} {x["class"]} hash={x["hash"]} rc={x["rc"]} removed={x["removed_rows"]} | {x["what"][:110]}')
p, c, u = tally["P"], tally["C"], tally["U"]
print(f'P caught {p[0]}/{p[1]} (pred 5-8) | C false alarms {c[1]-c[0]}/{c[1]} (pred 0-3) [spec rule: {c[1]-spec_c}/{c[1]}] | U correct {u[0]}/{u[1]} (pred 3-4)')
json.dump(rows, open(os.environ.get("SCORE_OUT", "/var/tmp/hcb1/score.json"), "w"), indent=1)
