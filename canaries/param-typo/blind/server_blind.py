"""
Local HTTP server for blind-testing param-typo-style checkers.

One path per case in cases_blind.py. Each path imitates a realistic public
API's treatment of an unknown query parameter: strict JSON/XML/CSV errors
that name or don't name the bad key, 200-with-a-warning shapes (body or
header), silent no-ops, parameters that never did anything, answers that
drift between identical calls, a dead address, redirects, and odd fallback
payloads that match neither the normal answer nor an error.

Stdlib only. Threaded. start() returns (server, base_url), bound to
127.0.0.1 on an OS-assigned port.
"""

import json
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs


def _json(obj, status=200, headers=None):
    body = json.dumps(obj).encode("utf-8")
    return status, (headers or []) + [("Content-Type", "application/json")], body


def _xml(s, status=200, headers=None):
    return status, (headers or []) + [("Content-Type", "application/xml")], s.encode("utf-8")


def _text(s, status=200, headers=None, ctype="text/plain"):
    return status, (headers or []) + [("Content-Type", ctype)], s.encode("utf-8")


def _unknown_keys(qs, known):
    return [k for k in qs if k != known]


# ---------------------------------------------------------------- NAMES IT --

def strict_json(qs):
    unknown = _unknown_keys(qs, "kind")
    if unknown:
        return _json({"error": f"unknown parameter: {unknown[0]}"}, status=400)
    items = [{"id": 1, "kind": "even"}, {"id": 2, "kind": "odd"}, {"id": 3, "kind": "even"}]
    kind = qs.get("kind", [None])[0]
    if kind:
        items = [i for i in items if i["kind"] == kind]
    return _json({"items": items})


def strict_xml(qs):
    unknown = _unknown_keys(qs, "sort")
    if unknown:
        return _xml(
            f"<error><param>{unknown[0]}</param><message>unrecognized parameter</message></error>",
            status=422,
        )
    items = ["b", "a", "c"]
    if qs.get("sort", [None])[0] == "asc":
        items = sorted(items)
    return _xml("<items>" + "".join(f"<item>{i}</item>" for i in items) + "</items>")


def strict_csv(qs):
    unknown = _unknown_keys(qs, "filter")
    if unknown:
        return _text(f"status=400\nerror=unknown_parameter\nparam={unknown[0]}\n", status=400)
    rows = ["id,name", "1,alpha", "2,beta", "3,gamma"]
    f = qs.get("filter", [None])[0]
    if f:
        rows = [rows[0]] + [r for r in rows[1:] if f in r]
    return _text("\n".join(rows), ctype="text/csv")


def half_named(qs):
    # Generic-looking error, but it literally echoes every received key,
    # including the misspelled one -> contains the word, but doesn't call
    # it out. Debatable NAMES IT.
    unknown = _unknown_keys(qs, "limit")
    if unknown:
        return _json({"error": "invalid request", "received_params": list(qs.keys())}, status=400)
    n = int(qs.get("limit", ["5"])[0])
    return _json({"items": list(range(n))})


# ----------------------------------------------------------------- REFUSES --

def vague_400(qs):
    unknown = _unknown_keys(qs, "page")
    if unknown:
        return _json({"error": "Bad Request"}, status=400)
    page = int(qs.get("page", ["1"])[0])
    return _json({"items": list(range((page - 1) * 3, page * 3))})


def vague_fault(qs):
    unknown = _unknown_keys(qs, "radius")
    if unknown:
        return _xml("<fault><faultString>Request could not be processed</faultString></fault>", status=500)
    r = int(qs.get("radius", ["1"])[0])
    return _json({"nearby": r * 2})


def vague_text(qs):
    unknown = _unknown_keys(qs, "since")
    if unknown:
        return _text("400 Bad Request\n", status=400)
    since = qs.get("since", ["2020"])[0]
    return _json({"events": [since]})


def vague_html(qs):
    unknown = _unknown_keys(qs, "category")
    if unknown:
        return _text("<html><body>Error: invalid request</body></html>", status=400, ctype="text/html")
    cat = qs.get("category", [None])[0]
    items = ["books", "tools", "food"]
    if cat:
        items = [i for i in items if i == cat]
    return _json({"items": items})


# ------------------------------------------------------------------- WARNS --

def warn_body_array(qs):
    unknown = _unknown_keys(qs, "token")
    body = {"results": [{"id": 1}, {"id": 2}]}
    if unknown:
        body["warnings"] = [f"Unrecognized parameter: {unknown[0]}"]
    return _json(body)


def warn_header(qs):
    unknown = _unknown_keys(qs, "unit")
    headers = []
    if unknown:
        headers.append(("X-API-Warnings", f"unrecognized parameter '{unknown[0]}'"))
    return _json({"results": [1, 2, 3]}, headers=headers)


def warn_xml(qs):
    unknown = _unknown_keys(qs, "scope")
    warn_block = ""
    if unknown:
        warn_block = f"<warnings><warning>unknown parameter: {unknown[0]}</warning></warnings>"
    return _xml(f"<response>{warn_block}<items><item>x</item></items></response>")


def warn_meta(qs):
    unknown = _unknown_keys(qs, "lang")
    body = {"data": [1, 2, 3]}
    if unknown:
        body["meta"] = {"notices": [f"ignored unrecognized query key: {unknown[0]}"]}
    return _json(body)


# --------------------------------------------------------------- IGNORES IT --

def ignore_list(qs):
    items = [{"id": 1, "status": "open"}, {"id": 2, "status": "closed"}, {"id": 3, "status": "open"}]
    status = qs.get("status", [None])[0]
    if status in ("open", "closed"):
        items = [i for i in items if i["status"] == status]
    return _json({"items": items})


def ignore_pagination(qs):
    items = list(range(10))
    size = qs.get("size", [None])[0]
    if size and size.isdigit():
        items = items[: int(size)]
    return _json({"items": items})


def ignore_xml(qs):
    locale = qs.get("locale", [None])[0]
    label = "bonjour" if locale == "fr" else "hello"
    return _xml(f"<greeting>{label}</greeting>")


def ignore_csv(qs):
    cols = ["id", "name", "price"]
    fields = qs.get("fields", [None])[0]
    if fields:
        wanted = fields.split(",")
        cols = [c for c in cols if c in wanted] or cols
    values = {"id": "1", "name": "widget", "price": "9.99"}
    return _text(",".join(cols) + "\n" + ",".join(values[c] for c in cols), ctype="text/csv")


# ---------------------------------------------------------------- CAN'T TELL --

def deprecated_fixed(qs):
    # Every call, regardless of params, gets the same canned notice.
    return _json({"deprecated": True, "message": "this API version is no longer supported"})


_cursor_counter_lock = threading.Lock()
_cursor_counter = {"n": 0}


def cursor_drift(qs):
    with _cursor_counter_lock:
        _cursor_counter["n"] += 1
        n = _cursor_counter["n"]
    q = qs.get("query", [None])[0]
    items = [f"result-for-{q}"] if q else ["result-a", "result-b"]
    return _json({"items": items, "cursor": f"tok-{n}", "generated_at": time.time()})


def invisible_param(qs):
    # "mode" is accepted but never actually affects anything.
    return _json({"items": ["a", "b", "c"]})


# ------------------------------------------------------------ SOMETHING ELSE --

def redirect_on_typo(qs):
    unknown = _unknown_keys(qs, "format")
    if unknown:
        return 302, [("Location", "/redirect-on-typo/canonical")], b""
    fmt = qs.get("format", ["json"])[0]
    return _json({"format": fmt, "items": [1, 2, 3]})


def redirect_on_typo_canonical(qs):
    return _json({"redirected": True, "items": [9, 9, 9]})


def mixed_signal(qs):
    unknown = _unknown_keys(qs, "view")
    if unknown:
        return _json({"safe_mode": True, "items": ["fallback-1"]})
    view = qs.get("view", [None])[0]
    items = ["full-1", "full-2", "full-3"]
    if view == "compact":
        items = items[:1]
    return _json({"items": items})


def debug_dump(qs):
    unknown = _unknown_keys(qs, "search")
    if unknown:
        raw = "&".join(f"{k}={v[0]}" for k, v in qs.items())
        return _text(f"DEBUG: received unrecognized input, raw query echo follows: {raw}")
    term = qs.get("search", [None])[0]
    items = ["apple", "banana"]
    if term:
        items = [i for i in items if term in i]
    return _json({"items": items})


def schema_flip(qs):
    unknown = _unknown_keys(qs, "type")
    if unknown:
        return _json({"data": {"entries": [1, 2, 3], "schema": "B"}})
    t = qs.get("type", [None])[0]
    items = [1] if t == "small" else [1, 2, 3]
    return _json({"items": items, "schema": "A"})


ROUTES = {
    "/strict-json": strict_json,
    "/strict-xml": strict_xml,
    "/strict-csv": strict_csv,
    "/half-named": half_named,
    "/vague-400": vague_400,
    "/vague-fault": vague_fault,
    "/vague-text": vague_text,
    "/vague-html": vague_html,
    "/warn-body-array": warn_body_array,
    "/warn-header": warn_header,
    "/warn-xml": warn_xml,
    "/warn-meta": warn_meta,
    "/ignore-list": ignore_list,
    "/ignore-pagination": ignore_pagination,
    "/ignore-xml": ignore_xml,
    "/ignore-csv": ignore_csv,
    "/deprecated-fixed": deprecated_fixed,
    "/cursor-drift": cursor_drift,
    "/invisible-param": invisible_param,
    "/redirect-on-typo": redirect_on_typo,
    "/redirect-on-typo/canonical": redirect_on_typo_canonical,
    "/mixed-signal": mixed_signal,
    "/debug-dump": debug_dump,
    "/schema-flip": schema_flip,
}


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args, **kwargs):
        pass

    def do_GET(self):
        parts = urlsplit(self.path)
        path = parts.path
        qs = parse_qs(parts.query, keep_blank_values=True)

        if path == "/always-fails":
            # Every request to this address dies mid-response: send a
            # truncated body (short of the declared Content-Length) and
            # shut the socket down, so the client fails fast instead of
            # hanging for a full timeout.
            try:
                self.send_response(200)
                self.send_header("Content-Length", "1000")
                self.end_headers()
                self.wfile.write(b'{"incomplete":')
                self.wfile.flush()
            except Exception:
                pass
            try:
                self.connection.shutdown(socket.SHUT_RDWR)
            except Exception:
                pass
            self.close_connection = True
            return

        handler = ROUTES.get(path)
        if handler is None:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return

        status, headers, body = handler(qs)
        self.send_response(status)
        for k, v in headers:
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        try:
            self.wfile.write(body)
        except Exception:
            pass


def start():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address
    base_url = f"http://{host}:{port}"
    return server, base_url
