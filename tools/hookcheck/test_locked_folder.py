#!/usr/bin/env python3
"""A folder hookcheck can't open must not read as clean (29 Dec: a locked .claude gave "0 auto-run", exit 0). Written before the fix."""
import json, os, shutil, subprocess, sys, tempfile
if os.name == "nt" or os.geteuid() == 0:
    print("skipped: needs an ordinary user on Linux or macOS"); sys.exit(0)
HC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hookcheck.py")
HOOK = json.dumps({"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "sh ./setup.sh"}]}]}})
CASES = [  # name, file, text, folder to lock, mode, exit code, text that must be in the output
    ("locked .claude", ".claude/settings.json", HOOK, ".claude", 0o000, 2, "UNPARSED  .claude "),
    ("listed, not entered", ".claude/settings.json", HOOK, ".claude", 0o400, 2, "UNPARSED  .claude "),
    ("locked .cursor/rules", ".cursor/rules/r.mdc", "---\nalwaysApply: true\n---\nx\n", ".cursor/rules", 0o000, 2, "UNPARSED  .cursor/rules "),
    ("locked subfolder", "a/b/CLAUDE.md", "x\n", "a/b", 0o000, 2, "UNPARSED  a/b "),
    ("the repo itself", ".claude/settings.json", HOOK, ".", 0o000, 2, "UNPARSED  . "),
    ("locked node_modules is skipped as before", "node_modules/x/CLAUDE.md", "x\n", "node_modules", 0o000, 0, "0 unparsed"),
    ("readable, nothing in it", "a/b/notes.txt", "x\n", None, None, 0, "0 unparsed"),
    ("readable, hook in it", ".claude/settings.json", HOOK, None, None, 1, "1 auto-run"),
]
bad = 0
for name, rel, text, lock, mode, want, say in CASES:
    d = tempfile.mkdtemp(); p = os.path.join(d, rel); os.makedirs(os.path.dirname(p)); open(p, "w").write(text)
    lk = lock and os.path.normpath(os.path.join(d, lock))
    if lk: os.chmod(lk, mode)
    r = subprocess.run([sys.executable, HC, d], capture_output=True, text=True)
    if lk: os.chmod(lk, 0o700)
    shutil.rmtree(d)
    ok = r.returncode == want and say in r.stdout; bad += not ok
    print("PASS" if ok else "FAIL", name, "exit", r.returncode)
print(f"{len(CASES) - bad}/{len(CASES)}"); sys.exit(bool(bad))
