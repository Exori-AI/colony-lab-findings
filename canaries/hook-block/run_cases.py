"""Which outputs of a PreToolUse guard stop a Bash call when the hook has "onFailure": "block"? No model or account needed.

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_cases.py package/claude            # all cases
    python3 run_cases.py package/claude deny empty # only these

A small local server plays the model: it asks for one Bash call that makes a file, and then stops.
"runs" means the file was there afterwards. Exit 0 if each case matched its guess, 1 if not, 2 if a guard never ran.
"""
import json, os, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DENY = json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "no"}})
# name: (what the guard prints, its exit code, my guess)
CASES = {
    "deny": (DENY, 0, "blocked"),
    "empty": ("", 0, "runs"),
    "cut in the middle": (DENY[:70], 0, "runs"),
    "cut by one character": (DENY[:-1], 0, "blocked"),
    "broken, no closing brace": ("{not valid json", 0, "runs"),
    "broken, closing brace": ("{not valid json}", 0, "blocked"),
    "log line, then deny": ("checking the command\n" + DENY, 0, "runs"),
    "deny, then log line": (DENY + "\ndone checking", 0, "runs"),
    "log line, then deny, exit 2": ("checking the command\n" + DENY, 2, "blocked"),
    "cut in the middle, exit 2": (DENY[:70], 2, "blocked"),
}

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

def run(program, printed, code, on_failure="block"):
    with tempfile.TemporaryDirectory() as home:
        home = Path(home)
        made, guarded, answers = home / "made", home / "guarded", []

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                results = [b for m in body.get("messages", []) if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
                if results: answers.append(results[-1]["content"])
                if any(t.get("name") == "Bash" for t in body.get("tools", [])) and not results:
                    block, stop = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": f"touch '{made}'", "description": "Make a file"}}, "tool_use"
                else:
                    block, stop = {"type": "text", "text": "done"}, "end_turn"
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                for e in events(block, stop):
                    self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        (home / "printed").write_text(printed)
        (home / "guard.sh").write_text(f"touch '{guarded}'\ncat '{home}/printed'\nexit {code}\n")
        hook = {"type": "command", "command": f"sh '{home}/guard.sh'", **({"onFailure": on_failure} if on_failure else {})}
        (home / "settings.json").write_text(json.dumps({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [hook]}]}}))
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
        subprocess.run([os.path.abspath(program), "-p", "go", "--allowedTools", "Bash", "--settings", str(home / "settings.json")],
                       cwd=home, env=env, capture_output=True, text=True, timeout=50)
        server.shutdown()
        if not guarded.exists() or not answers: return "guard never ran", ""
        return ("runs" if made.exists() else "blocked"), str(answers[-1])

def main(program, names):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    status = 0
    for name in names or CASES:
        printed, code, guess = CASES[name]
        got, answer = run(program, printed, code)
        status = 2 if got == "guard never ran" else max(status, int(got != guess))
        print(f"{name:30} exit {code}  guess {guess:8} got {got:8} {'' if got == guess else 'WRONG '}{answer.replace(chr(10), ' ')[:110]}", flush=True)
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2:]))
