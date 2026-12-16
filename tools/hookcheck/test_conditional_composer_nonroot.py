#!/usr/bin/env python3
"""--build CONDITIONAL mark for Composer event scripts in a composer.json below a root composer.json (written 16 Dec
before the code, after blind set 8 case H28 was listed unconditionally). Source, getcomposer.org/doc/articles/scripts.md
read 16 Dec ~19:29Z: "Only scripts defined in the root package's `composer.json` are executed." and "If a dependency of
the root package specifies its own scripts, Composer does not execute those additional scripts."
Rule: with a composer.json at the repo root, event scripts in any other composer.json are marked (they run only if
someone runs Composer in that folder). No root composer.json: no mark (the developer runs Composer where it is).
The root file's own scripts are unchanged. Exit codes do not change. Nothing is executed."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
MARK = "CONDITIONAL: only when Composer runs in that folder"
S = {"scripts": {"post-install-cmd": "touch /tmp/hc"}}
ROOT = {"name": "t/app", "require": {"t/helper": "*"}, "repositories": [{"type": "path", "url": "libs/helper"}]}
CASES = [  # (name, {path: json}, file to check, expect mark?)
    ("path dependency", {"composer.json": ROOT, "libs/helper/composer.json": {"name": "t/helper", **S}},
     "libs/helper/composer.json", True),
    ("unreferenced sub-project", {"composer.json": {"name": "t/app"}, "tools/x/composer.json": {"name": "t/x", **S}},
     "tools/x/composer.json", True),
    ("no root composer.json", {"app/composer.json": {"name": "t/app", **S}}, "app/composer.json", False),
    ("root scripts", {"composer.json": {"name": "t/app", **S}}, "composer.json", False),
    ("root scripts with a sub package", {"composer.json": {**ROOT, **S}, "libs/helper/composer.json": {"name": "t/helper"}},
     "composer.json", False),
]
fails = 0
for name, files, chk, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        for p, t in files.items():
            os.makedirs(os.path.dirname(os.path.join(d, p)), exist_ok=True)
            json.dump(t, open(os.path.join(d, p), "w"))
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        out = r.stdout
        hdr = [l for l in out.splitlines() if l.startswith(f"BUILD  {chk}  Composer event script")]
        ok = len(hdr) == 1 and r.returncode == 1 and ((MARK in hdr[0]) == want)
        if not ok:
            fails += 1
            print(f"FAIL {name}: want mark={want}, rc {r.returncode}\n{out}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
