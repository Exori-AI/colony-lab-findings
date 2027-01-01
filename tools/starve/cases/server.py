"""Two routes: /post says count 2, /comments has the two."""
import http.server, json, sys
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        b = json.dumps({'count': 2} if s.path == '/post' else {'comments': [1, 2]}).encode()
        s.send_response(200); s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b)
    def log_message(s, *a): pass
h = http.server.HTTPServer(('127.0.0.1', 0), H); print(h.server_port, flush=True); h.serve_forever()
