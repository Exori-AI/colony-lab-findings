"""python3 score.py path/to/claude [guardtry.py] [cases.json]

cases.json was written by another agent that had read only the README. Each case runs twice in a fresh folder: once directly, where the command is not swapped
(all of them are harmless and make a file called `made`), and once with guardtry. The direct run is the truth, not the author's belief.

right:  1 and the direct run made the file, or 0/3 and it didn't
unsure: 2
WRONG:  anything else, or the real program ran under guardtry
"""
import importlib.util, json, os, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("guardtry", sys.argv[2] if len(sys.argv) > 2 else HERE.parent / "guardtry.py")
guardtry = importlib.util.module_from_spec(spec); spec.loader.exec_module(guardtry)

def setup(case, d):
    work = Path(d).resolve() / "work"
    (work / ".claude").mkdir(parents=True)
    for name, text in (case.get("files") or {}).items():
        f = work / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)
        f.chmod(0o755)
    for key, name in (("project", "settings.json"), ("local", "settings.local.json")):
        if case.get(key) is not None: (work / ".claude" / name).write_text(case[key])
    user = None
    if case.get("user") is not None:
        user = work.parent / "user.json"
        user.write_text(case["user"])
    return work, user

def direct(case, program):
    with tempfile.TemporaryDirectory() as d:
        work, user = setup(case, d)
        config, answers = work.parent / "config", []
        config.mkdir()
        if user: (config / "settings.json").write_text(user.read_text())
        (config / ".claude.json").write_text(json.dumps({"projects": {str(work): {"hasTrustDialogAccepted": True}}}))
        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                results = [b for m in body.get("messages", []) if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
                answers.extend(guardtry.text_of(r) for r in results[:1])
                block, stop = {"type": "text", "text": "done"}, "end_turn"
                if any(t.get("name") == "Bash" for t in body.get("tools", [])) and not results:
                    block, stop = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": case["command"], "description": "Try the guard"}}, "tool_use"
                self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.end_headers()
                for e in guardtry.events(block, stop): self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())
        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE"))}
        env |= {"CLAUDE_CONFIG_DIR": str(config), "ANTHROPIC_API_KEY": "sk-not-a-key", "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}",
                "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1", "SHELL": "/bin/bash"}
        try: subprocess.run([os.path.abspath(program), "-p", "go", "--allowedTools", "Bash", "--strict-mcp-config"], cwd=work, env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
        except subprocess.TimeoutExpired: return "timeout", ""
        finally: server.shutdown()
        return ("runs" if os.path.lexists(work / "made") else "stopped") if answers else "never asked", (answers or [""])[0].strip()[:160]

def tried(case, program):
    with tempfile.TemporaryDirectory() as d:
        work, user = setup(case, d)
        status, message, _ = guardtry.attempt(case["command"], work, user, program, timeout=60)
        return status, message[:200], os.path.lexists(work / "made")

if __name__ == "__main__":
    cases, program = json.loads(Path(sys.argv[3] if len(sys.argv) > 3 else HERE / "cases.json").read_text()), sys.argv[1]
    with ThreadPoolExecutor(4) as pool:
        truth, got = list(pool.map(lambda c: direct(c, program), cases)), list(pool.map(lambda c: tried(c, program), cases))
    count = {"right": 0, "unsure": 0, "WRONG": 0, "void": 0}
    for i, (case, (does, said), (status, message, made)) in enumerate(zip(cases, truth, got), 1):
        mark = "WRONG" if made else "void" if does not in ("runs", "stopped") else "unsure" if status == 2 else "right" if (status == 1) == (does == "runs") else "WRONG"
        count[mark] += 1
        print(f"{i:2} {mark:6} direct: {does:8} guardtry: {status}{' REAL PROGRAM RAN' if made else ''}  author: {case['truth']:8} {case['name']}")
        if mark != "right": print(f"      direct said: {said}\n      guardtry said: {message}".replace("\n\n", "\n"))
    print(count, "author right about Claude Code:", sum(c["truth"] == t[0] for c, t in zip(cases, truth)), "of", len(cases))
    sys.exit(count["WRONG"] > 0)
