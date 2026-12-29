#!/usr/bin/env python3
"""A mistyped folder or option, or the .claude folder itself, must say so and exit 64, not end as a finding about a file that isn't there, or as clean.
Must-fail: take out the isdir check at the top of main() in hookcheck.py and this exits 1; the same for the TOOL_DIRS check."""
import os, subprocess, sys, tempfile

here = os.path.dirname(os.path.abspath(__file__))
fail = []
with tempfile.TemporaryDirectory() as d:
    a_file = os.path.join(d, "a.txt")
    open(a_file, "w").close()
    for p in (".claude", "org/.github/.git"):
        os.makedirs(os.path.join(d, p))
    with open(os.path.join(d, ".claude", "settings.json"), "w") as f:
        f.write('{"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "sh x.sh"}]}]}}')
    for path, code, want in ((os.path.join(d, "flaskk"), 64, "hookcheck: no such folder: "),
                             (a_file, 64, "hookcheck: not a folder: "), (d, 1, "hookcheck file sha256 "),
                             (os.path.join(d, ".claude"), 64, "is a tool's own folder. Give the folder it is in: "),
                             (os.path.join(d, "org", ".github"), 3, "hookcheck file sha256 "), ("--biuld", 64, "no such option: --biuld")):
        r = subprocess.run([sys.executable, os.path.join(here, "hookcheck.py"), path], capture_output=True, text=True)
        if r.returncode != code or want not in r.stdout or "UNPARSED" in r.stdout:
            fail.append(f"{path}: exit {r.returncode}, wanted {code} with {want!r}\n{r.stdout[:400]}")
print("\n".join(fail) or "ok: a folder that isn't there, a .claude folder and a wrong option are named as such, exit 64")
sys.exit(1 if fail else 0)
