#!/usr/bin/env python3
"""--build: lifecycle scripts of pnpm workspace members (written 16 Dec before the code). Source: pnpm.io/scripts,
read 16 Dec ~17:10Z: "`pnpm install` runs these scripts of each project in the workspace, in order: preinstall,
install, postinstall, preprepare, prepare, and postprepare." Members = package.json under the `packages:` globs of
pnpm-workspace.yaml (`!` globs excluded). npm/yarn workspaces are not covered by this check. Nothing is executed."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
def pkg(scripts):
    return json.dumps({"name": "m", "version": "1.0.0", "scripts": scripts})
PI = {"preinstall": "node x.js"}
CASES = [  # (name, workspace yaml or None, {member dir: scripts}, expected listed member paths)
    ("inline glob, preinstall", "packages: ['packages/*']\n", {"packages/a": PI}, ["packages/a/package.json"]),
    ("block list, postinstall", "packages:\n  - 'tools/*'\n", {"tools/t": {"postinstall": "node y.js"}},
     ["tools/t/package.json"]),
    ("prepare counts", "packages: ['packages/*']\n", {"packages/a": {"prepare": "node z.js"}}, ["packages/a/package.json"]),
    ("only build/test", "packages: ['packages/*']\n", {"packages/a": {"build": "tsc", "test": "jest"}}, []),
    ("outside globs", "packages: ['packages/*']\n", {"other/a": PI}, []),
    ("negated glob", "packages:\n  - 'packages/*'\n  - '!packages/b'\n", {"packages/a": PI, "packages/b": PI},
     ["packages/a/package.json"]),
    ("double star", "packages: ['apps/**']\n", {"apps/web/ui": PI}, ["apps/web/ui/package.json"]),
    ("no workspace file", None, {"packages/a": PI}, []),
    ("node_modules ignored", "packages: ['packages/**']\n", {"packages/a/node_modules/x": PI}, []),
]
fails = 0
for name, ws, members, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "package.json"), "w").write(pkg({}))
        if ws:
            open(os.path.join(d, "pnpm-workspace.yaml"), "w").write(ws)
        for m, sc in members.items():
            os.makedirs(os.path.join(d, m))
            open(os.path.join(d, m, "package.json"), "w").write(pkg(sc))
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        got = sorted(l.split()[1] for l in r.stdout.splitlines()
                     if l.startswith("BUILD  ") and "pnpm workspace project" in l)
        ok = got == sorted(want) and r.returncode == (1 if want else 0)
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want}, got {got}, rc {r.returncode}\n{r.stdout}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
