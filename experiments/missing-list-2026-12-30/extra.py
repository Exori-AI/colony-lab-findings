"""Added after the first result: the site sends fewer comments than its own "total" says. Not predicted."""
import collections, http.server, pathlib, subprocess, sys, threading
import score as s
s.CASES = {"short, one waiting": (200, {"items": s.C[:3], "total": 40}), "short, nobody waiting in it": (200, {"items": s.C[:2], "total": 40})}
class Q(s.S):
    def do_GET(self):
        self.path = "/" + ("short, one waiting" if self.path.startswith("/one") else "short, nobody waiting in it") + "/"; super().do_GET()
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
for g in "AB":
    for c in ("one", "nobody"):
        t = collections.Counter()
        for p in sorted((s.H / "runs" / g).glob("*/waiting.py")):
            r = subprocess.run([sys.executable, "-B", p, f"http://127.0.0.1:{srv.server_port}/{c}", "p1", "me"], capture_output=True, text=True, timeout=45)
            t["stops with an error" if r.returncode else "goes on as if the list were whole"] += 1
        print(g, c, dict(t))
