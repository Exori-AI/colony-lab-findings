#!/usr/bin/env python3
"""--build CONDITIONAL marks (written 16 Dec before the code, from Maven's profiles page, read 16 Dec ~16:56Z):
a Maven entry whose profile needs a -D property (name without '!', value absent or without '!') or has no
<activation> at all (only -P turns it on), or whose execution is bound to deploy, is marked CONDITIONAL.
!name, !value, activeByDefault, file/os/jdk-only, and the 'packaging' property (read from the pom since 3.9.0)
stay unmarked. Exit codes do not change. Nothing is executed."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
EXE = ("<build><plugins><plugin><artifactId>maven-antrun-plugin</artifactId><executions><execution><id>e</id>"
       "<phase>%s</phase><goals><goal>run</goal></goals></execution></executions></plugin></plugins></build>")
TOP = "<project><modelVersion>4.0.0</modelVersion>%s</project>\n"
def prof(act, ph="validate"):
    return TOP % f"<profiles><profile><id>p</id>{act}{EXE % ph}</profile></profiles>"
P = lambda inner: f"<activation><property>{inner}</property></activation>"
CASES = [  # (name, pom, expected substring in the BUILD block or None for "no CONDITIONAL")
    ("property name only", prof(P("<name>debug</name>")), "CONDITIONAL: needs -Ddebug"),
    ("property name + value", prof(P("<name>debug</name><value>true</value>")), "CONDITIONAL: needs -Ddebug=true"),
    ("property !name", prof(P("<name>!debug</name>")), None),
    ("property value !true", prof(P("<name>debug</name><value>!true</value>")), None),
    ("activeByDefault", prof("<activation><activeByDefault>true</activeByDefault></activation>"), None),
    ("no activation", prof(""), "CONDITIONAL: needs -P p"),
    ("file exists", prof("<activation><file><exists>pom.xml</exists></file></activation>"), None),
    ("property AND os", prof("<activation><os><family>unix</family></os><property><name>x</name></property>"
                             "</activation>"), "CONDITIONAL: needs -Dx"),
    ("packaging property", prof(P("<name>packaging</name><value>jar</value>")), None),
    ("top-level deploy", TOP % (EXE % "deploy"), "CONDITIONAL: only on mvn deploy"),
    ("top-level package", TOP % (EXE % "package"), None),
    ("top-level install", TOP % (EXE % "install"), None),
]
fails = 0
for name, pom, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "pom.xml"), "w").write(pom)
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        out = r.stdout
        ok = "BUILD  pom.xml" in out and r.returncode == 1 and (
            ("CONDITIONAL" not in out) if want is None else (want in out and "(1 conditional)" in out))
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want!r}, exit {r.returncode}\n{out[:400]}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
