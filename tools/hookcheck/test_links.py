#!/usr/bin/env python3
"""Symlinks in a cloned repo (2026-12-14, written before the fix; predictions in the commit message).
hookcheck reads through links. A link that leaves the repo or dangles must come back UNPARSED (rc 2) and be
named as a link: what it shows is not the repo's own file, and an agent that edits the link writes the target.
A link that stays inside the repo is ordinary and must not change the verdict."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
HOOK = json.dumps({"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "true"}]}]}})
fails = n = 0

def case(name, link_target, want_rc, outside=None, want_link=True):
    global fails, n
    n += 1
    with tempfile.TemporaryDirectory() as t:
        repo = os.path.join(t, "repo")
        os.makedirs(os.path.join(repo, ".claude"))
        if outside is not None:
            open(os.path.join(t, "outside.json"), "w").write(outside)
        open(os.path.join(repo, "inside.json"), "w").write("{}")
        os.symlink(link_target.replace("/", os.sep), os.path.join(repo, ".claude", "settings.json"))
        r = subprocess.run(HC + [repo], capture_output=True, text=True)
    ok = r.returncode == want_rc and (("symlink" in r.stdout) == want_link)
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  rc={r.returncode} {r.stdout[-200:]!r}"))
    fails += 0 if ok else 1

case("link to a hook file outside the repo", "../../outside.json", 2, outside=HOOK)
case("link to an empty file outside the repo", "../../outside.json", 2, outside="{}")
case("dangling link", "../../nonexistent.json", 2)
case("absolute link outside", "/etc/hostname", 2)
case("link inside the repo", "../inside.json", 0, want_link=False)
print(f"{n - fails}/{n} pass")
sys.exit(1 if fails else 0)
