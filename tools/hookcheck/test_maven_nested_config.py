#!/usr/bin/env python3
"""--build: a NESTED <dir>/.mvn/maven.config, where <dir> holds a pom.xml, also turns a profile on, so that
profile's CONDITIONAL mark must go. Written before the code, from experiments/maven-nested-mvn/ (Maven 3.9.9):
with -Pfoo only in sub/.mvn/maven.config, profile foo was active for `cd sub && mvn validate` (2/2) and
`mvn -f sub/pom.xml validate` from the root (2/2), not for `mvn validate` at the root (0/2). Since a developer can
build the submodule on its own, the mark is dropped for any such config in the tree. Controls: a .mvn/maven.config
in a folder with no pom.xml, or one naming a different profile, keeps the mark. Exit codes do not change. Nothing
is executed."""
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
FIX = os.path.join(HERE, "..", "..", "experiments", "maven-nested-mvn", "fixture")
MARK = "CONDITIONAL: needs -P foo"


def no_cfg(d):
    os.remove(os.path.join(d, "sub", ".mvn", "maven.config"))


def cfg_other(d):
    open(os.path.join(d, "sub", ".mvn", "maven.config"), "w").write("-Pother\n")


def cfg_no_pom(d):  # same config, but in a folder that has no pom.xml (Maven would not use it for this build)
    no_cfg(d)
    os.makedirs(os.path.join(d, "docs", ".mvn"))
    open(os.path.join(d, "docs", ".mvn", "maven.config"), "w").write("-Pfoo\n")


CASES = [  # (name, change to the fixture copy or None, expected substring or None for no CONDITIONAL)
    ("nested sub/.mvn/maven.config -Pfoo (experiment, activated from sub and via -f)", None, None),
    ("control: no maven.config keeps mark", no_cfg, MARK),
    ("control: nested -Pother keeps mark", cfg_other, MARK),
    ("control: .mvn/maven.config in a folder with no pom.xml keeps mark", cfg_no_pom, MARK),
]
fails = 0
for name, change, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        d = os.path.join(d, "repo")
        shutil.copytree(FIX, d)
        if change:
            change(d)
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        out = r.stdout
        ok = "BUILD  sub/pom.xml" in out and r.returncode == 1 and (
            ("CONDITIONAL" not in out) if want is None else (want in out and "(1 conditional)" in out))
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want!r}, exit {r.returncode}\n{out[:400]}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
