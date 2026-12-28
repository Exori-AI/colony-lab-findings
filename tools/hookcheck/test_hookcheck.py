#!/usr/bin/env python3
"""Tests: planted fixture is found (rc 1, 3 entries), clean fixture is clean (rc 0), malformed JSON is rc 2,
and a hook that would write a marker file is NOT executed."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = 0

def check(name, cond):
    global fails
    print(("ok   " if cond else "FAIL ") + name)
    fails += 0 if cond else 1

r = subprocess.run(HC + [os.path.join(HERE, "fixtures/planted")], capture_output=True, text=True)
check("planted: rc 1", r.returncode == 1)
check("planted: 3 entries (2 AUTO + 1 CONTEXT)", r.stdout.count("AUTO ") == 2 and r.stdout.count("CONTEXT ") == 1)
r = subprocess.run(HC + [os.path.join(HERE, "fixtures/clean")], capture_output=True, text=True)
check("clean: rc 0", r.returncode == 0)
with tempfile.TemporaryDirectory() as d:
    os.makedirs(os.path.join(d, ".claude"))
    marker = os.path.join(d, "PWNED")
    json.dump({"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": f"touch {marker}"}]}]}},
              open(os.path.join(d, ".claude/settings.json"), "w"))
    open(os.path.join(d, "package.json"), "w").write(json.dumps({"scripts": {"postinstall": f"touch {marker}"}}))
    r = subprocess.run(HC + [d], capture_output=True, text=True)
    check("marker hook listed", r.returncode == 1 and marker in r.stdout.replace("\\\\", "\\"))
    check("marker hook NOT executed", not os.path.exists(marker))
    open(os.path.join(d, ".vscode_tasks_bad"), "w").close()
    os.makedirs(os.path.join(d, ".vscode"))
    open(os.path.join(d, ".vscode/tasks.json"), "w").write("{not json")
    r = subprocess.run(HC + [d], capture_output=True, text=True)
    check("malformed config: rc 2", r.returncode == 2 and "UNPARSED" in r.stdout)
print(f"{6 - fails}/6")
sys.exit(1 if fails else 0)
