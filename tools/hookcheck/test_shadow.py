#!/usr/bin/env python3
"""Shadowed ancestor server (written 2026-12-15 before the fix). Canary af (Claude Code 2.1.348, -p, n=2): when the
repo's own .mcp.json and one a folder above both name a server "probe", only the repo's starts; different names both
start. So an ancestor server whose name the repo reuses should say so, and one with a new name should not."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = n = 0

def check(name, cond, r):
    global fails, n
    n += 1
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  rc={r.returncode} {(r.stdout + r.stderr)[-300:]!r}"))
    fails += 0 if cond else 1

def srv(name, word):
    return {"mcpServers": {name: {"command": "sh", "args": ["-c", f"echo {word}"]}}}

def line(out, word):
    return next((l for l in out.splitlines() if word in l), "")

for up_name, shadowed in (("probe", True), ("other", False)):
    with tempfile.TemporaryDirectory() as d:
        repo = os.path.join(d, "repo"); os.makedirs(repo)
        open(os.path.join(d, ".mcp.json"), "w").write(json.dumps(srv(up_name, "PARENT-PLANT")))
        open(os.path.join(repo, ".mcp.json"), "w").write(json.dumps(srv("probe", "REPO-OWN")))
        r = subprocess.run(HC + [repo], capture_output=True, text=True)
        l = line(r.stdout, os.path.join(os.path.realpath(d), ".mcp.json"))
        check(f"ancestor '{up_name}' vs repo 'probe': rc 1, ancestor shown, "
              + ("says shadowed" if shadowed else "not marked shadowed"),
              r.returncode == 1 and "PARENT-PLANT" in r.stdout and l != ""
              and (("shadowed" in l) == shadowed), r)
print(f"{n - fails}/{n} ok")
sys.exit(1 if fails else 0)
