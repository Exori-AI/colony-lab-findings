"""python3 blind/run.py : the 24 blind cases against param_typo.py"""
import pathlib, subprocess, sys
here = pathlib.Path(__file__).parent; sys.path.insert(0, str(here))
from cases_blind import CASES
import server_blind
s, base = server_blind.start(); ok = 0
for path, param, want, code, _ in CASES:
    r = subprocess.run([sys.executable, str(here.parent / "param_typo.py"), base + path, param, "--pause", "0"], capture_output=True, text=True)
    good = r.stdout.startswith(want) and r.returncode == code; ok += good
    print("ok  " if good else "MISS", path, "| want", want, code, "| got", r.stdout.split("\n")[0][:170].replace(base, ""), r.returncode, r.stderr[-200:])
print(f"{ok}/{len(CASES)}")
