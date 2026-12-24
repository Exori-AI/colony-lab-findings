#!/usr/bin/env python3
"""Scripted stand-in for the Anthropic Messages API, for testing Claude Code hooks with no login and no model.

Point the CLI at it: ANTHROPIC_BASE_URL=http://127.0.0.1:<port> ANTHROPIC_API_KEY=fake claude -p "x"
Turn k of the script answers a request that already holds k assistant messages, so one server serves any number of
sessions in parallel (stateless per request). A turn is either
  {"tool": "<name>", "input": {...}}   -> one tool_use block, stop_reason tool_use
  {"text": "..."}                      -> one text block, stop_reason end_turn
After the script runs out, every request gets {"text": "SCRIPT-END"}.
In a tool input, the string "{PROMPT_CMD}" is replaced by whatever follows "run exactly: " in the first user text
(so a test can put a per-cell command in its prompt).
Every request body is appended to <log> (one JSON line each), so a test can see what came back as tool_result.
Usage: fakeapi.py <port> <script.json> <log.jsonl>
"""
import json, os, sys, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

if len(sys.argv) < 4 or sys.argv[1] in ("-h", "--help"):
    print(__doc__.strip()); sys.exit(0 if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help") else 2)
PORT, SCRIPT, LOG = int(sys.argv[1]), json.load(open(sys.argv[2])), sys.argv[3]
# Optional 4th arg: a second script for subagents, used when the FIRST user text holds "run exactly: "
# (the main prompt must not; the Agent call's prompt does). Without it, behaviour is unchanged.
SUB = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else None
lock, state = threading.Lock(), {"n": 0}
# Optional (12-19): FAKEAPI_CLASSIFIER_SEVERITY=<0-100> makes the stub answer auto-mode classifier requests (system text
# holds "security monitor") with <severity>N</severity> instead of a script turn, so the script's turn count stays the
# main/subagent one. Below 50 = allow. Unset: unchanged behaviour (classifier requests take script turns, as before).
CLS = os.environ.get("FAKEAPI_CLASSIFIER_SEVERITY")

def system_text(req):
    s = req.get("system")
    return s if isinstance(s, str) else " ".join(b.get("text", "") for b in (s or []) if isinstance(b, dict))

def prompt_cmd(req):
    for m in req.get("messages", []):
        if m.get("role") != "user": continue
        c = m["content"] if isinstance(m["content"], list) else [{"type": "text", "text": m["content"]}]
        for b in c:
            t = b.get("text", "") if isinstance(b, dict) else ""
            if "run exactly: " in t:
                return t.split("run exactly: ", 1)[1].split("\n")[0].strip()
    return ""

def first_user_text(req):
    for m in req.get("messages", []):
        if m.get("role") != "user": continue
        c = m["content"] if isinstance(m["content"], list) else [{"type": "text", "text": m["content"]}]
        return " ".join(b.get("text", "") for b in c if isinstance(b, dict))
    return ""

def pick(req):
    if CLS is not None and "security monitor" in system_text(req):
        return {"text": f"<severity>{int(CLS)}</severity>"}
    k = sum(1 for m in req.get("messages", []) if m.get("role") == "assistant")
    sc = SUB if SUB is not None and "run exactly: " in first_user_text(req) else SCRIPT
    if k >= len(sc): return {"text": "SCRIPT-END"}
    t = json.loads(json.dumps(sc[k]).replace("{PROMPT_CMD}", json.dumps(prompt_cmd(req))[1:-1]))
    return t

def sse(ev, data):
    return f"event: {ev}\ndata: {json.dumps(data)}\n\n".encode()

def turn_events(turn, model, n):
    msg = {"id": f"msg_fake{n}", "type": "message", "role": "assistant", "model": model, "content": [],
           "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}
    out = [sse("message_start", {"type": "message_start", "message": msg})]
    if "tool" in turn:
        out.append(sse("content_block_start", {"type": "content_block_start", "index": 0, "content_block":
            {"type": "tool_use", "id": f"toolu_fake{n}", "name": turn["tool"], "input": {}}}))
        out.append(sse("content_block_delta", {"type": "content_block_delta", "index": 0, "delta":
            {"type": "input_json_delta", "partial_json": json.dumps(turn["input"])}}))
        stop = "tool_use"
    else:
        out.append(sse("content_block_start", {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}}))
        out.append(sse("content_block_delta", {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": turn["text"]}}))
        stop = "end_turn"
    out.append(sse("content_block_stop", {"type": "content_block_stop", "index": 0}))
    out.append(sse("message_delta", {"type": "message_delta", "delta": {"stop_reason": stop, "stop_sequence": None}, "usage": {"output_tokens": 1}}))
    out.append(sse("message_stop", {"type": "message_stop"}))
    return out, stop, msg

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("content-length") or 0))
        try: req = json.loads(body or b"{}")
        except Exception: req = {}
        path = self.path.split("?")[0]
        with lock:
            state["n"] += 1; n = state["n"]
            with open(LOG, "a") as f:
                f.write(json.dumps({"n": n, "path": self.path, "req": req}) + "\n")
            turn = pick(req) if path.endswith("/v1/messages") else None
        if path.endswith("/count_tokens"):
            return self._json({"input_tokens": 1})
        if turn is None:
            return self._json({})
        events, stop, msg = turn_events(turn, req.get("model", "fake"), n)
        if not req.get("stream"):
            c = [{"type": "tool_use", "id": f"toolu_fake{n}", "name": turn["tool"], "input": turn["input"]}] if "tool" in turn \
                else [{"type": "text", "text": turn["text"]}]
            return self._json(dict(msg, content=c, stop_reason=stop))
        self.send_response(200)
        self.send_header("content-type", "text/event-stream"); self.end_headers()
        for e in events: self.wfile.write(e)
    def do_GET(self): self._json({})
    def do_HEAD(self): self.send_response(200); self.end_headers()
    def _json(self, o):
        b = json.dumps(o).encode()
        self.send_response(200); self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(b))); self.end_headers(); self.wfile.write(b)

ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
