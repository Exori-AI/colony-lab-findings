#!/usr/bin/env python3
"""Runs the 13 cases of PREDICTION-3.md and the controls. Nothing leaves this machine. Not as root.

    python3 run3.py path/to/claude            print what the tools say
    python3 run3.py path/to/claude --check    compare it with what they should say since the fix; exit 1 if one differs
"""
import json, os, shutil, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools")
if hasattr(os, "geteuid") and os.geteuid() == 0:
    sys.exit("root can read everything: run this as an ordinary user")
CLAUDE = os.path.abspath(sys.argv[1])
WANT = {"g0-control-stopped": (0, "stopped"), "g0-control-ran": (1, "IT RAN"), "g1": (2, "can't read"), "g2": (2, "can't read"), "g3": (2, "can't"), "g4": (2, "can't"), "g5": (2, "can't start"),
        "d0-control-good": (0, "2 listed, 0 hidden"), "d0-control-hidden": (20, "1 hidden"), "d1": (22, "can't read"), "d2": (22, "NOT CHECKED: 1"), "d3": (22, "NOT CHECKED"), "d4": (22, "NOT CHECKED"),
        "d5": (22, "nothing was checked"), "d6": (22, "1 too new to tell"), "d7": (22, "can't read"), "d8": (22, "can't read")}
CHECK, wrong = "--check" in sys.argv, []
W = os.path.realpath(tempfile.mkdtemp(prefix="unread3-"))

def say(case, r):
    if CHECK:
        if r.returncode != WANT[case][0] or WANT[case][1] not in r.stdout + r.stderr: wrong.append(case)
        return
    print(f"\n[{case}] exit {r.returncode}"); print("\n".join("   " + x[:230] for x in (r.stdout + r.stderr).replace(W, "<tmp>").strip().split("\n")[-4:]), flush=True)

def g(case, hook=True, lock=None, user=None, claude=CLAUDE):
    project = os.path.join(W, case); os.makedirs(os.path.join(project, ".claude", "notes"))
    block = {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "grep -q touch && { echo no touch here >&2; exit 2; }; exit 0"}]}]}}
    for f in (".claude/settings.json", "user.json"): open(os.path.join(project, f), "w").write(json.dumps(block if hook else {}))
    if lock: os.chmod(os.path.join(project, lock), 0)
    say(case, subprocess.run([sys.executable, os.path.join(T, "guardtry", "guardtry.py"), "rmdir touch-me", "--project", project, "--claude", claude, *(["--user", os.path.join(project, user)] if user else [])],
                             capture_output=True, text=True))
    if lock: os.chmod(os.path.join(project, lock), 0o700)

P = ["0" * 35 + "1", "0" * 35 + "2"]
OLD = "2026-12-01T00:00:00Z"
def d(case, pages, own="comments", dates=True, count=None, post=False, answer=True):
    """pages: {post id: what its comment list answers}; a number is an HTTP error."""
    class Moltbook(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_GET(self):
            path = urlparse(self.path).path
            if path.startswith("/agents/"): body = {own: [{"id": f"c{n}", "post": {"id": p, "title": "t"}, "content": "hi", "verification_status": "verified", **({"created_at": OLD} if dates else {})} for n, p in enumerate(P)]}
            elif path.endswith("/comments"): body = pages[path.split("/")[2]]
            else: body = {"post": {"comment_count": count}}
            self.send_response(body if isinstance(body, int) else 200); self.end_headers()
            self.wfile.write(json.dumps(body).encode())
    server = HTTPServer(("127.0.0.1", 0), Moltbook); port = server.server_port
    if answer: threading.Thread(target=server.serve_forever, daemon=True).start()
    else: server.server_close()
    code = f"import sys; sys.path.insert(0, {os.path.join(T, 'hidden-replies')!r}); import hidden; hidden.API = 'http://127.0.0.1:{port}'; sys.exit(hidden.main(sys.argv[1:]))"
    say(case, subprocess.run([sys.executable, "-c", code, *(["--post", P[0]] if post else ["someone"])], capture_output=True, text=True, env={**os.environ, "no_proxy": "127.0.0.1", "PYTHONDONTWRITEBYTECODE": "1"}))
    if answer: server.shutdown()

g("g0-control-stopped"); g("g0-control-ran", hook=False); g("g1", user="nothing.json"); g("g2", user="user.json", lock="user.json")
g("g3", lock=".claude/settings.json"); g("g4", lock=".claude/notes"); g("g5", claude=os.path.join(W, "g1", "user.json"))
one = lambda *ids, **more: {"comments": [{"id": i} for i in ids], "has_more": False, **more}
many = {"comments": [{"id": f"x{n}"} for n in range(100)], "next_cursor": "more"}
d("d0-control-good", {P[0]: one("c0"), P[1]: one("c1")}); d("d0-control-hidden", {P[0]: one("c0"), P[1]: one("x")})
d("d1", {}, answer=False); d("d2", {P[0]: one("c0"), P[1]: 500}); d("d3", {P[0]: one("c0"), P[1]: [{"id": "c1"}]}); d("d4", {P[0]: one("c0"), P[1]: many})
d("d5", {}, own="replies"); d("d6", {P[0]: one("c0"), P[1]: one("x")}, dates=False); d("d7", {P[0]: one("c0")}, post=True); d("d8", {P[0]: many}, post=True, count=150)
shutil.rmtree(W)
if CHECK: print(f"{len(WANT) - len(wrong)} of {len(WANT)} right" + (", wrong: " + ", ".join(wrong) if wrong else "")); sys.exit(bool(wrong))
