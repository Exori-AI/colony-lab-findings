#!/usr/bin/env python3
"""Runs the 14 cases of PREDICTION-4.md and the controls. Nothing leaves this machine. Not as root.

    python3 run4.py            print what cutwatch says
    python3 run4.py --check    compare it with what it should say since the fix; exit 1 if one differs
"""
import glob, json, os, subprocess, sys, tempfile
TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "cutcheck", "cutwatch.py")
if hasattr(os, "geteuid") and os.geteuid() == 0:
    sys.exit("root can read everything: run this as an ordinary user")
WANT = {}
CHECK, wrong = "--check" in sys.argv, []
W = os.path.realpath(tempfile.mkdtemp(prefix="unread4-"))
ROWS = [{"id": f"p{n}", "note": f"as measured {n}"} for n in range(20)]

def rows(p, a):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f: f.writelines(json.dumps(r) + "\n" for r in a)

class S:
    def __init__(s, case):
        s.case, s.w, s.store, s.said, s.locked = case, os.path.join(W, case, "work"), os.path.join(W, case, "store"), [], []
        rows(s.w + "/raw.jsonl", ROWS); rows(s.w + "/sub/deep.jsonl", ROWS[:5])
        with open(s.w + "/t.csv", "w") as f: f.write("q,a\n" + "".join(f"question {n},answer {n}\n" for n in range(20)))
        os.makedirs(s.store)
    def run(s, args, text=""):
        return subprocess.run([sys.executable, TOOL, *args], input=text, capture_output=True, text=True, cwd=W, env={**os.environ, "CUTWATCH_DIR": s.store, "PYTHONDONTWRITEBYTECODE": "1"})
    def ev(s, name, sid="s1"):
        r = s.run([], json.dumps({"session_id": sid, "hook_event_name": name, "cwd": s.w}))
        s.said.append(f"{name} {sid}: " + (json.loads(r.stdout)["systemMessage"] if r.stdout.strip() else "-") + r.stderr)
    def cut(s, a=ROWS[3:]): rows(s.w + "/raw.jsonl", a)
    def lock(s, p, mode=0):
        for x in glob.glob(p) or sys.exit(f"{s.case}: nothing to lock at {p}"): s.locked.append((x, os.stat(x).st_mode)); os.chmod(x, mode)
    def end(s, *args):
        r = s.run(args or ["--last"])
        for x, mode in s.locked[::-1]: os.chmod(x, mode)
        text = "\n".join(s.said[-1:] + [r.stdout + r.stderr]).replace(W, "<tmp>")
        if CHECK:
            if r.returncode != WANT[s.case][0] or not all(x in text for x in WANT[s.case][1:]): wrong.append(s.case)
            return
        print(f"\n[{s.case}] exit {r.returncode}"); print("\n".join("   " + x[:260] for x in text.strip().split("\n")[:9]), flush=True)

s = S("w0-control-quiet"); s.ev("SessionStart"); s.ev("Stop"); s.end()
s = S("w0-control-gone"); s.ev("SessionStart"); s.cut(); s.ev("Stop"); s.end()
s = S("w1"); s.lock(s.w + "/sub"); s.ev("SessionStart"); s.end()
s = S("w2"); s.lock(s.w + "/raw.jsonl"); s.ev("SessionStart"); s.end()
s = S("w3"); s.ev("SessionStart"); s.lock(s.w + "/sub"); s.ev("Stop"); s.end()
s = S("w4"); s.ev("SessionStart"); s.cut(); s.lock(s.w + "/raw.jsonl"); s.ev("Stop"); s.end()
s = S("w5"); s.ev("SessionStart"); s.cut(); s.lock(s.store + "/s1/files/0.jsonl"); s.ev("Stop"); s.end()
s = S("w6"); s.ev("SessionStart"); s.cut(); s.lock(s.store + "/s1/record.json"); s.ev("Stop"); s.end()
s = S("w7"); s.ev("SessionStart"); s.cut(ROWS + [{"id": f"n{n}", "note": "new"} for n in range(5)]); s.ev("Stop"); s.ev("SessionStart", "s2"); s.cut(ROWS); s.lock(s.store + "/s2"); s.ev("Stop", "s2"); s.said = []; s.end()
s = S("w8"); s.ev("SessionStart"); s.ev("Stop"); s.cut(); s.lock(s.store + "/last-*.json"); s.ev("SessionStart", "s2"); s.end()
s = S("w9"); s.ev("SessionStart"); s.cut(); s.ev("Stop"); s.lock(s.store + "/gone.jsonl"); s.end("--about", s.w + "/raw.jsonl")
s = S("w10"); s.ev("SessionStart"); s.cut(); s.ev("Stop")
with open(s.store + "/gone.jsonl", "a") as f: f.write('{"at": "2026-12-2')
s.end("--about", s.w + "/raw.jsonl")
s = S("w11"); s.ev("SessionStart"); open(s.store + "/gone.jsonl", "a").close(); s.lock(s.store + "/gone.jsonl"); s.cut(); s.ev("Stop"); s.end()
s = S("w12"); s.ev("SessionStart"); s.lock(s.w); s.ev("Stop"); s.end()
s = S("w13"); s.ev("SessionStart"); s.ev("Stop"); s.lock(s.w + "/sub"); s.ev("SessionStart", "s2"); s.end()
s = S("w14"); s.lock(s.store, 0o500); s.ev("SessionStart"); s.end()
if CHECK:
    print(f"{len(WANT) - len(wrong)} of {len(WANT)} right" + (f"; not: {', '.join(wrong)}" if wrong else "")); sys.exit(bool(wrong))
