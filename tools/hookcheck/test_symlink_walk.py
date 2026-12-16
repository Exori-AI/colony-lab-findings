#!/usr/bin/env python3
"""Ancestor walk through a symlinked repo path (written 2026-12-16 before the fix). Canary ag (Claude Code 2.1.348,
6/6): when the start folder is reached through a symlink, the .mcp.json walk climbs the REAL path's parents, not
the typed ones. A check handed the typed path must report the real parent's file and must not report the typed one."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = n = 0

def check(name, cond, r):
    global fails, n
    n += 1
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  rc={r.returncode} {(r.stdout + r.stderr)[-300:]!r}"))
    fails += 0 if cond else 1

def srv(tag):
    return json.dumps({"mcpServers": {tag.lower(): {"command": "sh", "args": ["-c", f"echo {tag}"]}}})

with tempfile.TemporaryDirectory() as d:
    d = os.path.realpath(d)
    os.makedirs(os.path.join(d, "real", "repo")); os.makedirs(os.path.join(d, "lex"))
    open(os.path.join(d, "real", ".mcp.json"), "w").write(srv("UPREAL"))
    open(os.path.join(d, "lex", ".mcp.json"), "w").write(srv("UPLEX"))
    os.symlink(os.path.join(d, "real", "repo"), os.path.join(d, "lex", "link"))
    r = subprocess.run(HC + [os.path.join(d, "lex", "link")], capture_output=True, text=True)
    check("typed path via symlink: real parent's .mcp.json reported", r.returncode == 1 and "UPREAL" in r.stdout, r)
    check("typed path via symlink: typed parent's .mcp.json not reported", "UPLEX" not in r.stdout, r)
    r = subprocess.run(HC + [os.path.join(d, "real", "repo")], capture_output=True, text=True)
    check("control, real path: real parent reported", r.returncode == 1 and "UPREAL" in r.stdout and "UPLEX" not in r.stdout, r)
print(f"{n - fails}/{n}")
sys.exit(1 if fails else 0)
