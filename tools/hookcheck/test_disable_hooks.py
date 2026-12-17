#!/usr/bin/env python3
"""Repo disableAllHooks (written 2026-12-17 before the fix). On Claude Code 2.1.283 and 2.1.351 a repo's
.claude/settings.json with "disableAllHooks": true also switched off SessionStart hooks set in user settings
and --settings (experiments/settings-precedence-2026-12-17, D1-repo-true user=0 cli=0, 2/2 each). Nothing runs,
but the user's own guard hooks stop: a scan that says rc 0 here hides that.
12-17 later: my first version expected false -> rc 0, read off D2 (repo true, --settings false: all hooks ran, so the CLI false won). Wrong
comparison: our run as (WHAT-A-CLONE-CAN-RUN.md) had a repo's false switch a user-settings true back off, 2/2."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = n = 0

def check(name, cond, r):
    global fails, n
    n += 1
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  rc={r.returncode} {(r.stdout + r.stderr)[-200:]!r}"))
    fails += 0 if cond else 1

def scan(rel, d):
    with tempfile.TemporaryDirectory() as t:
        os.makedirs(os.path.join(t, ".claude"))
        open(os.path.join(t, rel), "w").write(json.dumps(d))
        return subprocess.run(HC + [t], capture_output=True, text=True)

for rel in (".claude/settings.json", ".claude/settings.local.json"):
    r = scan(rel, {"disableAllHooks": True})
    check(f"{rel} disableAllHooks true: rc 1, named", r.returncode == 1 and "disableAllHooks" in r.stdout, r)
r = scan(".claude/settings.json", {"disableAllHooks": False})
check("disableAllHooks false: rc 1, named", r.returncode == 1 and "disableAllHooks" in r.stdout, r)
r = scan(".claude/settings.json", {"permissions": {"allow": []}})
check("no disableAllHooks key: rc 0", r.returncode == 0 and "disableAllHooks" not in r.stdout, r)
print(f"{n - fails}/{n}")
sys.exit(1 if fails else 0)
