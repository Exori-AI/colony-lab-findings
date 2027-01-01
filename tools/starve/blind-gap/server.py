#!/usr/bin/env python3
"""Local JSON server for the checker scripts (127.0.0.1:8917)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

BUCKETS = ["bucket-%02d" % i for i in range(64)]
CERTS = {"www": 80, "api": 62, "mail": 45, "git": 71}


def route(path, query):
    page = int(query.get("page", ["1"])[0])
    parts = path.strip("/").split("/")
    if path == "/api/alerts":
        return {"page": page, "pages": 4, "alerts": [
            {"id": page * 10 + i, "severity": "warning", "open": True} for i in range(3)]}
    if path == "/api/config":
        return {"version": "4.2.1", "flags": ["a", "b"]}
    if path == "/api/jobs":
        return {"page": page, "pages": 3, "jobs": [
            {"id": page * 100 + i, "state": "failed" if (page, i) == (2, 1) else "done"}
            for i in range(5)]}
    if path == "/api/runs":
        return {"page": page, "pages": 2, "runs": [
            {"id": page * 100 + i, "result": "failed" if (page, i) == (1, 2) else "ok"}
            for i in range(4)]}
    if len(parts) == 3 and parts[1] == "health":
        return {"service": parts[2], "status": "up"}
    if path == "/api/items":
        cursor = int(query.get("cursor", ["0"])[0])
        return {"items": ["item-%d" % (cursor * 3 + i) for i in range(3)],
                "next": cursor + 1 if cursor < 3 else None}
    if path == "/api/nodes":
        return {"page": page, "pages": 4, "nodes": [
            {"name": "node-%d-%d" % (page, i), "ready": True} for i in range(2)]}
    if path == "/api/certs":
        return {"hosts": list(CERTS)}
    if len(parts) == 3 and parts[1] == "certs" and parts[2] in CERTS:
        return {"host": parts[2], "days_left": CERTS[parts[2]]}
    if len(parts) == 3 and parts[1] == "queues":
        return {"queue": parts[2], "depth": 3}
    if path == "/api/buckets":
        return {"buckets": BUCKETS}
    if len(parts) == 3 and parts[1] == "buckets" and parts[2] in BUCKETS:
        return {"name": parts[2], "public": False}
    return None


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        data = route(url.path, parse_qs(url.query))
        code = 200
        if data is None:
            code, data = 404, {"error": "not found"}
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8917), Handler).serve_forever()
