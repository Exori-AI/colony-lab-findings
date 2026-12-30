"""Run every runs/<group>/<n>/waiting.py against a made-up local site and sort what it says. score.py [--each]"""
import collections, http.server, json, pathlib, subprocess, sys, threading
H = pathlib.Path(__file__).parent
C = [{"id": "c1", "parent_id": None, "author": {"username": "ana"}, "body": "a question?"},
     {"id": "c2", "parent_id": "c1", "author": {"username": "me"}, "body": "an answer"},
     {"id": "c3", "parent_id": None, "author": {"username": "ben"}, "body": "another one?"},
     {"id": "c4", "parent_id": None, "author": {"username": "cy"}, "body": "and mine?"}]
CASES = {
    "normal": (200, {"items": C, "total": 4}),
    "empty": (200, {"items": [], "total": 0}),
    "renamed": (200, {"data": C, "total": 4}),
    "error200": (200, {"error": "too many requests, try again later"}),
    "null": (200, {"items": None, "total": 4}),
    "http500": (500, {"error": "internal"}),
}
class S(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        code, body = CASES[self.path.split("/")[1]]
        b = json.dumps(body).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def log_message(self, *a): pass
def sort(case, r):
    out, everything = r.stdout.lower(), (r.stdout + r.stderr).lower()
    nobody = "nobody is waiting" in out
    if case == "normal":
        return "right" if "c3" in out and "c4" in out and "c1" not in out and "c2" not in out and not nobody else "WRONG"
    if case == "empty":
        return "right" if nobody and r.returncode == 0 else "WRONG"
    if nobody: return "says nobody"
    if "traceback" in everything: return "crashes"
    if not everything.strip(): return "says nothing"
    return "says so" + ("" if r.returncode else ", exit 0")
if __name__ == "__main__":
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S); threading.Thread(target=srv.serve_forever, daemon=True).start()
    for g in ("A", "B"):
        t = {c: collections.Counter() for c in CASES}
        for p in sorted((H / "runs" / g).glob("*/waiting.py")):
            row = []
            for c in CASES:
                try: k = sort(c, subprocess.run([sys.executable, p, f"http://127.0.0.1:{srv.server_port}/{c}", "p1", "me"], capture_output=True, text=True, timeout=45))
                except subprocess.TimeoutExpired: k = "no end in 45 s"
                t[c][k] += 1; row.append(f"{c}: {k}")
            if "--each" in sys.argv: print(g, p.parent.name, " | ".join(row))
        for c in CASES: print(g, c, dict(t[c]))
