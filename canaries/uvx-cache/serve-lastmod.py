# Local PEP 503 index for run as. usage: python3 serve-lastmod.py PORT WHEELDIR PUBFILE MAXAGE
# Copy of serve-etag.py (HEAD kept), with Last-Modified = PUBFILE mtime instead of an ETag; If-Modified-Since >= mtime gets 304.
# Each request is logged as: <requestline> | ims=<If-Modified-Since or -> | <status>
import sys, os, http.server, email.utils
port, wdir, pub, maxage = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _log(self, st): open(pub + ".log", "a").write(f"{self.requestline} | ims={self.headers.get('If-Modified-Since') or '-'} | {st}\n")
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
            mt = int(os.path.getmtime(pub)); lm = email.utils.formatdate(mt, usegmt=True); ims = self.headers.get("If-Modified-Since")
            try: imt = int(email.utils.parsedate_to_datetime(ims).timestamp()) if ims else None
            except Exception: imt = None
            if imt is not None and mt <= imt:
                self._log(304); self.send_response(304); self.send_header("Last-Modified", lm)
                self.send_header("Cache-Control", f"max-age={maxage}"); self.end_headers(); return
            self._log(200); self.send_response(200); self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(b))); self.send_header("Last-Modified", lm)
            self.send_header("Cache-Control", f"max-age={maxage}"); self.end_headers(); self.wfile.write(b)
        elif self.path.startswith("/files/") and os.path.basename(self.path) in names:
            b = open(os.path.join(wdir, os.path.basename(self.path)), "rb").read(); self._log(200)
            self.send_response(200); self.send_header("Content-Type", "application/octet-stream")
            self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        else:
            self._log(404); self.send_response(404); self.end_headers()
http.server.ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
