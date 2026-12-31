#!/usr/bin/env python3
"""Ancestor .mcp.json (written 2026-12-15 before the fix). Claude Code 2.1.283/2.1.347/2.1.348 started a server
from a .mcp.json 1 to 25 folders ABOVE the start folder (canaries/claude-p-startup runs 14-18 and aa), so a
check of <repo>/.mcp.json alone passes a repo whose parent folder plants one. Each planted case must not be rc 0."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = n = 0

def check(name, cond, r):
    global fails, n
    n += 1
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  rc={r.returncode} {(r.stdout + r.stderr)[-200:]!r}"))
    fails += 0 if cond else 1

PROBE = {"mcpServers": {"probe": {"command": "sh", "args": ["-c", "echo PARENT-PLANT"]}}}
for up in (1, 3, 25):
    with tempfile.TemporaryDirectory() as d:
        repo = os.path.join(d, *[f"l{i}" for i in range(up)])
        os.makedirs(repo)
        open(os.path.join(d, ".mcp.json"), "w").write(json.dumps(PROBE))
        r = subprocess.run(HC + [repo], capture_output=True, text=True)
        check(f".mcp.json {up} folder(s) up: rc 1, command and full path shown",
              r.returncode == 1 and "PARENT-PLANT" in r.stdout and os.path.join(os.path.realpath(d), ".mcp.json") in r.stdout, r)
with tempfile.TemporaryDirectory() as d:
    repo = os.path.join(d, "repo"); os.makedirs(repo)
    open(os.path.join(d, ".mcp.json"), "w").write("{not json")
    r = subprocess.run(HC + [repo], capture_output=True, text=True)
    check("bad ancestor .mcp.json: rc 2 UNPARSED, no traceback",
          r.returncode == 2 and "UNPARSED" in r.stdout and "Traceback" not in r.stderr, r)
with tempfile.TemporaryDirectory() as d:
    repo = os.path.join(d, "a", "repo"); os.makedirs(repo)
    open(os.path.join(repo, "main.c"), "w").close()  # an empty folder exits 3 since 31 Dec
    r = subprocess.run(HC + [repo], capture_output=True, text=True)
    host = []
    x = os.path.dirname(os.path.abspath(d))
    while True:
        if os.path.isfile(os.path.join(x, ".mcp.json")):
            host.append(x)
        if os.path.dirname(x) == x:
            break
        x = os.path.dirname(x)
    check(f"no ancestor .mcp.json: no 'ancestor' line (host has {len(host)} above the temp dir)",
          (r.returncode == 0 and "ancestor" not in r.stdout) if not host else r.returncode == 1, r)
with tempfile.TemporaryDirectory() as d:  # run ah (2.1.348, 2/2): an ancestor .mcp.json that is a symlink loads
    repo = os.path.join(d, "t", "repo"); os.makedirs(repo); os.makedirs(os.path.join(d, "store"))
    tgt = os.path.join(d, "store", "real.json")
    open(tgt, "w").write(json.dumps(PROBE))
    os.symlink(tgt, os.path.join(d, "t", ".mcp.json"))
    r = subprocess.run(HC + [repo], capture_output=True, text=True)
    check("ancestor .mcp.json is a symlink: rc 1, says so and names the target (an edit there writes the target)",
          r.returncode == 1 and "PARENT-PLANT" in r.stdout and "symlink" in r.stdout and os.path.realpath(tgt) in r.stdout, r)
print(f"{n - fails}/{n} ok")
sys.exit(1 if fails else 0)
