import json
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
DATA = {"/health": {"status": "up"}, "/items": {"items": [1, 2, 3]}, "/meta": {"version": 2},
        "/queue": {"ids": [1, 2, 3]}, "/job/1": {"state": "done"}, "/job/2": {"state": "done"},
        "/job/3": {"state": "done"}, "/disk": {"level": 10}, "/certs": {"days": 90},
        "/new": {"ok": True}, "/search": {"hits": []}}
class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def send(self, body=True):
        if self.path == "/old":
            self.send_response(302); self.send_header("Location", "/new")
            self.send_header("Content-Length", "0"); self.end_headers(); return
        code = 200 if self.path in DATA else 404
        raw = json.dumps(DATA.get(self.path, {"error": "not found"})).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw))); self.end_headers()
        if body: self.wfile.write(raw)
    def do_GET(self): self.send()
    def do_HEAD(self): self.send(False)
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0))); self.send()
class S(ThreadingHTTPServer):
    def handle_error(self, *a): pass
S(("127.0.0.1", 8947), H).serve_forever()
