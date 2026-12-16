#!/usr/bin/env python3
"""--build: a top-level .mvn/maven.config that turns a profile on for a plain `mvn` run removes that profile's
CONDITIONAL mark (review note 4). Written before the code, from experiments/maven-config-profile-2026-12-16/
(Maven 3.9.9, 3/3 cases as predicted): a `-P<id>` line activates profile <id> (fixture A); a `-D<name>=<value>`
line activates a profile with <activation><property><name>name</name> and no <value> (fixture B); with no
maven.config that profile stays off (fixture C). Only those exact forms were run. Forms not run in the experiment
(--activate-profiles=, -Pa,b, -P !x, several args on one line) bear on profiles but are not trusted: they also
remove the mark, because over-reporting is the safe side. A flag that does not bear on profiles, or a -P/-D for a
different profile/property, keeps the mark. Exit codes do not change. Nothing is executed."""
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
FIX = os.path.join(HERE, "..", "..", "experiments", "maven-config-profile-2026-12-16", "fixtures")

CASES = [  # (name, fixture, maven.config text or None to keep the fixture's own, expected substring or None)
    ("A: -Pp1 (experiment, activated)", "A", None, None),
    ("B: -Drunit=true (experiment, activated)", "B", None, None),
    ("C: no maven.config (experiment, not activated)", "C", None, "CONDITIONAL: needs -Drunit"),
    ("control: unrelated flag -B keeps -P mark", "A", "-B\n", "CONDITIONAL: needs -P p1"),
    ("control: unrelated flag -B keeps -D mark", "B", "-B\n", "CONDITIONAL: needs -Drunit"),
    ("control: other property keeps -D mark", "B", "-Dother=true\n", "CONDITIONAL: needs -Drunit"),
    ("control: other profile keeps -P mark", "A", "-Pother\n", "CONDITIONAL: needs -P p1"),
    ("untested --activate-profiles= (conservative)", "A", "--activate-profiles=p1\n", None),
    ("untested -Pa,b list (conservative)", "A", "-Pother,p1\n", None),
    ("untested -P !x deactivation (conservative)", "A", "-P !p1\n", None),
    ("untested several args on one line (conservative)", "A", "-B -Pp1\n", None),
    ("untested several args, -D (conservative)", "B", "-B -Drunit=true\n", None),
]
fails = 0
for name, fx, cfg, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        d = os.path.join(d, "repo")
        shutil.copytree(os.path.join(FIX, fx), d)
        if cfg is not None:
            os.makedirs(os.path.join(d, ".mvn"), exist_ok=True)
            open(os.path.join(d, ".mvn", "maven.config"), "w").write(cfg)
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        out = r.stdout
        ok = "BUILD  pom.xml" in out and r.returncode == 1 and (
            ("CONDITIONAL" not in out) if want is None else (want in out and "(1 conditional)" in out))
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want!r}, exit {r.returncode}\n{out[:400]}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
