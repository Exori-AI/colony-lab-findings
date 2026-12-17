# Minimal PEP 503 index on 127.0.0.1 for run ap. usage: python3 serve.py PORT WHEELDIR PUBFILE [maxage]
# PUBFILE lists the wheel names currently "published" (one per line); the page is rebuilt on every request.
# With maxage set, every response carries Cache-Control: max-age=<maxage> (PyPI's simple pages send max-age=600).
import sys, os, http.server
port, wdir, pub = int(sys.argv[1]), sys.argv[2], sys.argv[3]
maxage = sys.argv[4] if len(sys.argv) > 4 else None
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): open(pub + ".log", "a").write(self.requestline + "\n")
    def _hdr(self, ctype, n):
        self.send_response(200); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(n))
        if maxage: self.send_header("Cache-Control", f"max-age={maxage}")
        self.end_headers()
    def do_HEAD(self):
        self._head_only = True; self.do_GET()
    def do_GET(self):
        head = getattr(self, '_head_only', False)
        names = [l.strip() for l in open(pub) if l.strip()]
        if self.path.rstrip("/") in ("/simple/hcpkg",):
            body = "<html><body>" + "".join(f'<a href="/files/{n}">{n}</a>' for n in names) + "</body></html>"
            b = body.encode(); self._hdr("text/html", len(b)); head or self.wfile.write(b)
        elif self.path.startswith("/files/") and os.path.basename(self.path) in names:
            b = open(os.path.join(wdir, os.path.basename(self.path)), "rb").read(); self._hdr("application/octet-stream", len(b)); head or self.wfile.write(b)
        else:
            self.send_response(404); self.end_headers()
http.server.HTTPServer(("127.0.0.1", port), H).serve_forever()
