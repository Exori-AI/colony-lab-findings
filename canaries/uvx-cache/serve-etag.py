# Local PEP 503 index for run ar. usage: python3 serve-etag.py PORT WHEELDIR PUBFILE MAXAGE
# Like serve.py, plus: /simple/hcpkg/ carries ETag = "sha256 of the body"[:16]; a matching If-None-Match gets 304.
# Each request is logged as: <requestline> | inm=<If-None-Match or -> | <status>
import sys, os, hashlib, http.server
port, wdir, pub, maxage = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _log(self, st): open(pub + ".log", "a").write(f"{self.requestline} | inm={self.headers.get('If-None-Match') or '-'} | {st}\n")
    def do_HEAD(self):  # attempt 1 (no HEAD) voided c1 with a 501, same as run ap attempt 1
        names = [l.strip() for l in open(pub) if l.strip()]
        if self.path.startswith("/files/") and os.path.basename(self.path) in names:
            n = os.path.getsize(os.path.join(wdir, os.path.basename(self.path))); self._log("200 HEAD")
            self.send_response(200); self.send_header("Content-Type", "application/octet-stream")
            self.send_header("Content-Length", str(n)); self.end_headers()
        else:
            self._log("404 HEAD"); self.send_response(404); self.end_headers()
    def do_GET(self):
        names = [l.strip() for l in open(pub) if l.strip()]
        if self.path.rstrip("/") == "/simple/hcpkg":
            b = ("<html><body>" + "".join(f'<a href="/files/{n}">{n}</a>' for n in names) + "</body></html>").encode()
            tag = '"' + hashlib.sha256(b).hexdigest()[:16] + '"'
            if self.headers.get("If-None-Match") == tag:
                self._log(304); self.send_response(304); self.send_header("ETag", tag)
                self.send_header("Cache-Control", f"max-age={maxage}"); self.end_headers(); return
            self._log(200); self.send_response(200); self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(b))); self.send_header("ETag", tag)
            self.send_header("Cache-Control", f"max-age={maxage}"); self.end_headers(); self.wfile.write(b)
        elif self.path.startswith("/files/") and os.path.basename(self.path) in names:
            b = open(os.path.join(wdir, os.path.basename(self.path)), "rb").read(); self._log(200)
            self.send_response(200); self.send_header("Content-Type", "application/octet-stream")
            self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        else:
            self._log(404); self.send_response(404); self.end_headers()
http.server.ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
