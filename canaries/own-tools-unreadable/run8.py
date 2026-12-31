#!/usr/bin/env python3
"""Runs the 9 cases of PREDICTION-8.md and two controls. Nothing leaves this machine. Linux (it uses /dev/full), not as root.

    python3 run8.py [path/to/cutwatch.py]
"""
import glob, json, os, subprocess, sys, tempfile
TOOL = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "cutcheck", "cutwatch.py")
if os.geteuid() == 0:
    sys.exit("root can read everything: run this as an ordinary user")
W = os.path.realpath(tempfile.mkdtemp(prefix="unread8-"))
ROWS = [{"id": f"p{n}", "note": f"as measured {n}"} for n in range(20)]
LINES = [json.dumps(r) + "\n" for r in ROWS]

class S:
    def __init__(s, case):
        s.case, s.w, s.store, s.said, s.undo = case, os.path.join(W, case, "work"), os.path.join(W, case, "store"), [], []
        os.makedirs(s.w); os.makedirs(s.store); s.data(LINES)
    def data(s, lines):
        with open(s.w + "/raw.jsonl", "w") as f: f.writelines(lines)
    def ev(s, name, sid="s1", out=subprocess.PIPE):
        r = subprocess.run([sys.executable, TOOL], input=json.dumps({"session_id": sid, "hook_event_name": name, "cwd": s.w}), stdout=out, stderr=subprocess.PIPE, text=True, cwd=W,
                           env={**os.environ, "CUTWATCH_DIR": s.store, "PYTHONDONTWRITEBYTECODE": "1"})
        s.said.append(f"{name} {sid}: " + (json.loads(r.stdout)["systemMessage"] if (r.stdout or "").strip() else "-" if out == subprocess.PIPE else "(not delivered)"))
    def lock(s, p, mode=0):
        for x in glob.glob(p) or sys.exit(f"{s.case}: nothing to lock at {p}"): s.undo.append((os.chmod, x, os.stat(x).st_mode)); os.chmod(x, mode)
    def full(s): os.symlink("/dev/full", s.store + "/gone.jsonl"); s.undo.append((os.remove, s.store + "/gone.jsonl"))
    def mend(s):
        for f, *a in s.undo: f(*a)
    def end(s):
        n = sum("3 of 20 rows gone" in x for x in s.said)
        print(f"\n[{s.case}] {'NAMED' if n else 'LOST'}, {n} times"); print("\n".join("   " + x.replace(W, "<tmp>").replace("\n", "\n      ")[:420] for x in s.said[-2:]), flush=True)
        if not n and s.case.startswith("b0"):       # added after the first run
            sys.exit("\nThis control has nothing in the way, so cutwatch itself doesn't work here (is cutcheck.py beside it?). The other cases would say LOST for that reason.")

FULL = open("/dev/full", "w")
def at_stop(case, trouble, out=subprocess.PIPE):
    s = S(case); s.ev("SessionStart"); s.data(LINES[3:]); trouble(s); s.ev("Stop", out=out); s.mend(); s.ev("Stop"); s.end()
def between(case, trouble, out=subprocess.PIPE, mended=None):
    s = S(case); s.ev("SessionStart"); s.ev("Stop"); s.data(LINES[3:]); trouble(s); s.ev("SessionStart", "s2", out=out); s.mend()
    if mended: s.data(mended)
    s.ev("SessionStart", "s3"); s.end()

at_stop("b0-control-stop", lambda s: None)
between("b0-control-between", lambda s: None)
at_stop("b1", S.full)
at_stop("b2", lambda s: None, FULL)
at_stop("b3", lambda s: s.lock(s.store + "/s1", 0o500))
at_stop("b4", lambda s: s.lock(s.w + "/raw.jsonl"))
between("b5", lambda s: s.lock(s.store + "/last-*.json"))
between("b6", S.full)
between("b7", lambda s: s.lock(s.w + "/raw.jsonl"))
between("b8", lambda s: s.data(LINES[3:-1] + [LINES[-1][:9]]), mended=LINES[3:])
between("b9", lambda s: None, FULL)
