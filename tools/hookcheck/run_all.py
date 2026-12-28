#!/usr/bin/env python3
"""python3 run_all.py: every test_*.py here, one line each; on a failure the end of its output. Exit 0 if all pass."""
import glob, os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bad, all_ = [], sorted(glob.glob("test_*.py"))
for t in all_:
    r = subprocess.run([sys.executable, t], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    lines = r.stdout.decode("utf-8", "replace").splitlines() or ["(no output)"]
    print("ok  " if r.returncode == 0 else "FAIL", t, ascii(lines[-1][:160]), flush=True)
    if r.returncode:
        bad.append(t); [print("     ", ascii(x[:400])) for x in [y for y in lines if "FAIL" in y][:12] or lines[-6:]]
print(f"{len(all_) - len(bad)} of {len(all_)} test files pass")
sys.exit(bool(bad))
