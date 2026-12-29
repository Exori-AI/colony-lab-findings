#!/usr/bin/env python3
"""hookcheck, npx-shadow and guardtry give exit 1 a meaning, and a Python program that crashes exits 1 too. So: a fault put into each on purpose must not exit 1."""
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
bad = 0
for path, args, want in (("hookcheck/hookcheck.py", ["."], 2), ("npx-shadow/npx_shadow.py", ["README.md"], 3), ("guardtry/guardtry.py", ["rm x"], 2)):
    src = open(os.path.join(HERE, path), encoding="utf-8").read()
    name = "attempt" if "guardtry" in path else "main"
    broken, n = re.subn(rf"^def {name}\(.*\):\n", lambda m: m[0] + "    raise KeyError('on purpose')\n", src, flags=re.M)
    with tempfile.TemporaryDirectory() as d:
        copy = os.path.join(d, os.path.basename(path)); open(copy, "w", encoding="utf-8").write(broken)
        r = subprocess.run([sys.executable, copy, *args], capture_output=True, text=True, encoding="utf-8", cwd=d)
    ok = n == 1 and r.returncode == want and "on purpose" in r.stdout
    bad += not ok
    print("right" if ok else "WRONG", path, "exit", r.returncode)
sys.exit(bool(bad))
