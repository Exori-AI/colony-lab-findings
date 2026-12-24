"""A small local server with one known behaviour per path. The checks in cases.py run against it."""
import json, http.server, time, urllib.parse as U

ROWS = [{"id": n, "kind": "even" if n % 2 == 0 else "odd", "name": f"row {n}"} for n in range(1, 41)]


class H(http.server.BaseHTTPRequestHandler):
    hits = tries = 0

    def log_message(self, *a): pass

    def say(self, code, obj, headers=()):
        b = obj.encode() if isinstance(obj, str) else json.dumps(obj).encode()
        self.send_response(code)
        for k, v in headers: self.send_header(k, v)
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        H.hits += 1
        u = U.urlparse(self.path); q = dict(U.parse_qsl(u.query, keep_blank_values=True)); p = u.path
        bad = [k for k in q if k not in ("kind", "limit")]
        rows = [r for r in ROWS if q.get("kind", r["kind"]) == r["kind"]][:int(q.get("limit", 40))]
        if p == "/names":                      # 400 and says which word
            return self.say(400, {"error": f"Unknown parameter: {bad[0]}"}) if bad else self.say(200, rows)
        if p == "/names-header":               # 404, empty page, the word is in a header
            return self.say(404, "", [("message", f"Invalid parameter {bad[0]}")]) if bad else self.say(200, rows)
        if p == "/refuses":                    # 400, no word
            return self.say(400, {"error": "invalid query"}) if bad else self.say(200, rows)
        if p == "/refuses-echo":               # 400, repeats the address but never says which word
            return self.say(400, {"error": "invalid query", "url": self.path}) if bad else self.say(200, rows)
        if p == "/ignores": return self.say(200, rows)
        if p == "/ignores-echo":               # ignores it, but the address (with the typo) is in the answer
            return self.say(200, {"self": "http://x" + self.path, "rows": rows})
        if p == "/ignores-clock":              # ignores it, and the answer has a clock and a request number
            return self.say(200, {"took": time.time(), "request": H.hits, "rows": rows})
        if p == "/warns":                      # 200, but a warning names the word
            return self.say(200, {"warnings": [f"Unrecognized parameter: {b}" for b in bad], "rows": rows})
        if p == "/empty":                      # 200 with nothing in it
            return self.say(200, [] if bad else rows)
        if p == "/ignores-live":               # ignores it; each row carries a number that moves, on the long list only
            return self.say(200, rows if len(rows) < 40 else [dict(r, seen=H.hits * 100 + r["id"], score=H.hits + r["id"] / 7) for r in rows])
        if p == "/ignores-shuffle":            # ignores it; the order is new each time and one row in ten comes and goes
            r2 = [r for r in rows if len(rows) < 40 or (r["id"] + H.hits) % 10]
            return self.say(200, r2[H.hits % 7:] + r2[:H.hits % 7])
        if p == "/newest":                     # a typo gets its own list, which is neither one, with a moving number
            return self.say(200, [{"id": 500 + n, "seen": H.hits + n} for n in range(20)] if bad else rows)
        if p == "/random-plain":               # steady with the filter, never the same answer twice without it
            return self.say(200, rows if "kind" in q else [{"id": H.hits * 1000 + n} for n in range(20)])
        if p == "/gone":                       # says it failed, with status 200
            return self.say(200, {"success": False, "errors": ["this version is gone"]})
        if p == "/no-effect": return self.say(200, ROWS)          # the right spelling changes nothing either
        if p == "/random":                     # never the same answer twice
            return self.say(200, [{"id": H.hits * 1000 + n} for n in range(20)])
        if p == "/crash":                      # falls over on a word it doesn't know, every time
            return self.say(500, "Internal Server Error") if bad else self.say(200, rows)
        if p == "/crash-names":                # the same, and the word is in the error
            return self.say(500, {"fault": f"no such field: {bad[0]}"}) if bad else self.say(200, rows)
        if p == "/hiccup":                     # ignores it, but the first try fails for another reason
            H.tries += bool(bad)
            return self.say(500, "try again") if bad and H.tries == 1 else self.say(200, rows)
        if p == "/busy-typo":                  # too busy each time the typo is asked
            return self.say(503, "busy") if bad else self.say(200, rows)
        if p == "/own-page":                   # the right spelling changes nothing, a typo gets a page of its own
            return self.say(200, {"redirected": True, "rows": [9, 9]} if bad else ROWS)
        if p == "/cut":                        # the typo's answer breaks off halfway
            if not bad: return self.say(200, rows)
            self.send_response(200); self.send_header("Content-Length", "5000"); self.end_headers()
            self.wfile.write(json.dumps(rows).encode()[:300]); self.close_connection = True; return
        if p == "/small-echo":                 # ignores it; two rows and a link to the page itself, so the link is a third of the answer
            return self.say(200, {"self": "http://x" + self.path, "rows": [r["id"] for r in rows[:2]]})
        if p == "/small-echo-honest":          # the same small answer, but a typo gives rows of its own
            return self.say(200, {"self": "http://x" + self.path, "rows": [77, 78] if bad else [r["id"] for r in rows[:2]]})
        if p == "/noisy-plain":                # ignores it; without a filter each row has three numbers that change every time
            return self.say(200, rows if len(rows) < 40 else [dict(r, a=H.hits + r["id"] / 7, b=H.hits + r["id"] / 9, c=H.hits + r["id"] / 11, d=H.hits + r["id"] / 13) for r in rows])
        if p == "/needs-one":                  # leaving it out is an error, misspelling it isn't
            return self.say(200, rows) if q else self.say(400, {"error": "give me a filter"})
        if p == "/typo-drops":                 # a typo gives most of the plain list, not all of it
            return self.say(200, ROWS[:30] if bad else rows)
        if p == "/typo-drops-more":            # the same, and the right spelling changes nothing
            return self.say(200, ROWS[:30] if bad else ROWS)
        if p == "/down": return self.say(503, "busy")
        if p == "/limit":                      # the typo request happens to hit a rate limit
            return self.say(429, "slow down") if bad else self.say(200, rows)
        if p == "/text": return self.say(200, "\n".join(r["name"] for r in rows))
        self.say(404, "no such path")


def start():
    import threading
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, f"http://127.0.0.1:{s.server_address[1]}"
