"""Run blindcheck.py on sessions of a real Claude Code whose model is replaced by a script. No account needed.

    python3 try_cases.py /path/to/claude cases.json

A case: {"name", "files": {path: text}, "agent": "general-purpose", "task": "...", "steps": [[tool, input], ...], "words": [...], "exit": 0|20|22, "from": "part of the line that names the source"}
Paths starting with ~/ are the user's config folder, ~memory/ is the memory folder, the rest is the project. In files and steps, {work} is the project folder.
The sub-agent takes the steps one by one and then says "done". Exit 0 if every case came out as labelled.
"""
import json, os, re, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "canaries" / "hook-block"))
from run_cases import events


def run(program, case):
    with tempfile.TemporaryDirectory() as home:
        home = Path(home).resolve(); work = home / "work"; work.mkdir()
        steps = json.loads(json.dumps(case.get("steps", [])).replace("{work}", str(work)))
        parent = case.get("parent", "Please hand this over.")

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                messages = body.get("messages", [])
                done = json.dumps(messages).count('"type": "tool_result"')
                main = json.dumps(parent)[1:-1] in json.dumps(messages) and any(t.get("name") == "Agent" for t in body.get("tools", []))
                block, stop = {"type": "text", "text": "done"}, "end_turn"
                if main and not done:
                    block, stop = {"type": "tool_use", "id": "toolu_main", "name": "Agent", "input": {"description": case["name"][:40], "prompt": case["task"],
                                   "subagent_type": case.get("agent", "general-purpose"), "run_in_background": False}}, "tool_use"
                elif not main and body.get("tools") and done < len(steps):
                    block, stop = {"type": "tool_use", "id": f"toolu_{done}", "name": steps[done][0], "input": steps[done][1]}, "tool_use"
                self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.end_headers()
                for e in events(block, stop): self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        memory = home / "config/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(work)) / "memory"
        for path, text in case.get("files", {}).items():
            p = memory / path[8:] if path.startswith("~memory/") else home / "config" / path[2:] if path.startswith("~/") else work / path
            p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text.replace("{work}", str(work)))
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash", "LANG": "C.UTF-8",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1", **case.get("env", {})}
        subprocess.run(["git", "init", "-q"], cwd=work, env=env, check=True)
        subprocess.run([os.path.abspath(program), "-p", parent, "--allowedTools", "Agent,Read,Bash,Grep,Glob,Write,Edit"], cwd=work, env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
        server.shutdown()
        got = subprocess.run([sys.executable, HERE / "blindcheck.py", *[x for w in case.get("words", []) for x in ("--word", w)]], cwd=work, env=env, capture_output=True, text=True)
        return got.returncode, (got.stdout + got.stderr).replace(str(home), "~")


def main(program, path):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    cases = json.loads(Path(path).read_text()); right = 0
    with ThreadPoolExecutor(4) as pool: got = list(pool.map(lambda c: run(program, c), cases))
    for c, (code, out) in zip(cases, got):
        lines = [l for l in out.splitlines() if "REACHED" in l]
        ok = code == c["exit"] and (not c.get("from") or any(c["from"].casefold() in l.casefold() for l in lines))
        right += ok
        print(f"{'ok  ' if ok else 'MISS'} exit {code}, label {c['exit']}  {c['name']}")
        for l in lines if ok else out.splitlines(): print("       ", l.strip()[:220])
    print(f"{right} of {len(cases)} as labelled")
    return right != len(cases)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
