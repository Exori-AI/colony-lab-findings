"""Run compare.sh, or your own steps, inside the Bash tool of any Claude Code program, without a model or an account.

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_version.py package/claude              # compare.sh
    python3 run_version.py package/claude steps.sh     # or any file of commands

A small local server plays the model: it asks for one Bash call and then stops. The program gets
an empty config folder and a made-up key, and talks to 127.0.0.1 only for model calls.
"""
import json, os, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

COMPARE = Path(__file__).resolve().parent / "compare.sh"
SCRIPT = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else COMPARE
found = []

def events(block, stop):
    start = {"type": "text", "text": ""} if block["type"] == "text" else {**block, "input": {}}
    delta = ({"type": "text_delta", "text": block["text"]} if block["type"] == "text"
             else {"type": "input_json_delta", "partial_json": json.dumps(block["input"])})
    yield {"type": "message_start", "message": {"id": "msg_1", "type": "message", "role": "assistant", "model": "stand-in", "content": [],
           "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}}
    yield {"type": "content_block_start", "index": 0, "content_block": start}
    yield {"type": "content_block_delta", "index": 0, "delta": delta}
    yield {"type": "content_block_stop", "index": 0}
    yield {"type": "message_delta", "delta": {"stop_reason": stop, "stop_sequence": None}, "usage": {"output_tokens": 1}}
    yield {"type": "message_stop"}

class Model(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        results = [b for m in body.get("messages", []) if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
        has_bash = any(t.get("name") == "Bash" for t in body.get("tools", []))
        if results: found.append(results[-1]["content"])
        if has_bash and not results:
            block, stop = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": f"source '{SCRIPT}'", "description": "Compare"}}, "tool_use"
        else:
            block, stop = {"type": "text", "text": "done"}, "end_turn"
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        for e in events(block, stop):
            self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

def main(program):
    server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with tempfile.TemporaryDirectory() as home:
        env = {"PATH": os.environ["PATH"], "HOME": home, "CLAUDE_CONFIG_DIR": home + "/config", "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
        run = subprocess.run([os.path.abspath(program), "-p", "go", "--allowedTools", "Bash"], cwd=home, env=env, capture_output=True, text=True, timeout=100)
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    if not found:
        print("the Bash call never came back:", run.stdout[-500:], run.stderr[-500:]); return 2
    out = found[-1]
    out = out if isinstance(out, str) else "".join(b.get("text", "") for b in out)
    print(out)
    return 0 if SCRIPT != COMPARE or "guesses right" in out else 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
