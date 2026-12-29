#!/usr/bin/env python3
"""Fifth round: failclosed.sh when it can't read what the guard said. See PREDICTION-5.md.

    python3 run5.py [path/to/failclosed.sh]
    python3 run5.py --check    compare it with what it should do since the fix; exit 1 if one differs"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if a != "--check"]
TOOL = os.path.abspath(args[0]) if args else os.path.join(HERE, "..", "..", "tools", "failclosed", "failclosed.sh")
DENY = """echo '{"decision":"deny","reason":"no"}'"""
CASES = {   # name: (guard, what's in the way, denied since the fix?)
    "control-deny": (DENY, "", True),
    "control-blank": ("cat >/dev/null", "", False),
    "f1": (DENY + '; rm -f "$TMPDIR"/*', "", True),
    "f2": (DENY + " 2>/dev/null; exit 0", "full", True),
    "f3": (DENY + " >&2", "python", True),
    "f4": ("""echo '{"decision":"allow"}'""", "python", True),
    "f5": (DENY, "notmp", True),
    "f6": (DENY, "locked", True),
}
wrong = []
for form in "spec", "claude":
    for name, (guard, way, want) in CASES.items():
        with tempfile.TemporaryDirectory() as d:
            tmp, bin_, g = d + "/tmp", d + "/bin", d + "/guard.sh"
            os.mkdir(tmp); os.mkdir(bin_)
            open(g, "w").write(guard + "\n")
            if way == "locked": os.chmod(g, 0)
            if way == "python": os.symlink("/bin/false" if os.path.exists("/bin/false") else "/usr/bin/false", bin_ + "/python3")
            env = dict(os.environ, TMPDIR=tmp + "/none" if way == "notmp" else tmp, FAILCLOSED_FORMAT=form, PATH=bin_ + ":" + os.environ["PATH"])
            # with the signal ignored, a write over the limit fails as on a full disk
            pre = "trap '' XFSZ; ulimit -f 0; " if way == "full" else ""
            r = subprocess.run(["sh", "-c", pre + 'exec sh "$0" sh "$1"', TOOL, g], input="{}", capture_output=True, text=True, env=env)
            denied = r.returncode == 2 or '"decision":"deny"' in r.stdout
            print(f"{form:6} {name:13} {'denied' if denied else 'GOES THROUGH':12} exit {r.returncode} | {r.stdout.strip()[:110]} | {r.stderr.strip()[:110]}")
            if denied != want: wrong.append(f"{form} {name}")
if "--check" in sys.argv:
    print(f"{2 * len(CASES) - len(wrong)} of {2 * len(CASES)} right", *wrong)
    sys.exit(bool(wrong))
