"""Does a byte-order mark before the frontmatter stop the hooks in an agent or skill file? No model or account needed.

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.358 && tar xzf anthropic-*.tgz
    python3 run.py package/claude

A local server plays the model. It starts the project's agent (or its skill) and then asks for one Read.
The file's own PreToolUse hook writes a line when that happens. Each row runs twice.
"Trusted" is the answer Claude Code saves when you say Yes to its question about the folder; here the test writes it.
Exit 0 if every row matched its guess, 1 if not, 2 if a control failed or the agent or skill never got to its Read.
"""
import json, os, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hook-block"))
from run_cases import events

TASK, BODY = "Count the lighthouses on the northern coast.", "You count lighthouses."
# kind, folder trusted, byte-order mark, hooks in the file, my guess: does the hook run?   Rows without the mark are controls.
ROWS = [("agent", True, False, False, False), ("agent", True, False, True, True), ("agent", True, True, True, True),
        ("agent", False, False, True, False), ("agent", False, True, True, False),
        ("skill", True, False, False, False), ("skill", True, False, True, True), ("skill", True, True, True, True),
        ("skill", False, False, True, True), ("skill", False, True, True, True)]


def one(program, kind, trusted, mark, hooks):
    with tempfile.TemporaryDirectory() as home:
        home, reads = Path(home).resolve(), []
        log = home / "ran.txt"

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                said = json.dumps(body.get("messages", []))
                tools = {t.get("name") for t in body.get("tools", [])}
                sub = TASK in said and "Go." not in said
                block, stop = {"type": "text", "text": "done"}, "end_turn"
                def use(name, given):
                    return {"type": "tool_use", "id": f"toolu_{name}", "name": name, "input": given}, "tool_use"
                if "toolu_Read" in said: reads.append(BODY in json.dumps(body))
                elif sub or "toolu_Skill" in said: block, stop = use("Read", {"file_path": str(home / "work/a.txt")})
                elif "toolu_Agent" not in said and "Go." in said and tools:
                    block, stop = use("Agent", {"description": "Count", "prompt": TASK, "subagent_type": "counter", "run_in_background": False}) if kind == "agent" else use("Skill", {"skill": "counter"})
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                for e in events(block, stop):
                    self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        part = f"hooks:\n  PreToolUse:\n    - hooks:\n        - type: command\n          command: echo ran >> '{log}'\n" if hooks else ""
        text = ("\ufeff" if mark else "") + f"---\nname: counter\ndescription: Counts things.\n{part}---\n\n{BODY}\n"
        path = home / "work/.claude" / ("agents/counter.md" if kind == "agent" else "skills/counter/SKILL.md")
        path.parent.mkdir(parents=True)
        path.write_text(text, encoding="utf-8")
        (home / "work/a.txt").write_text("three\n")
        (home / "config").mkdir()
        if trusted: (home / "config/.claude.json").write_text(json.dumps({"projects": {str(home / "work"): {"hasTrustDialogAccepted": True}}}))
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash", "LANG": "C.UTF-8",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
        subprocess.run([os.path.abspath(program), "-p", "Go.", "--allowedTools", "Agent,Skill,Read"], cwd=home / "work", env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=90)
        server.shutdown()
        return any(reads), log.exists()


def main(program):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    status = 0
    print(f"{'file':8}{'trusted':9}{'mark':6}{'hooks':7}{'its text and the Read arrived':32}{'hook ran':12}guess")
    for kind, trusted, mark, hooks, guess in ROWS:
        runs = [one(program, kind, trusted, mark, hooks) for _ in range(2)]
        arrived, ran = [r[0] for r in runs], [r[1] for r in runs]
        if not all(arrived) or (not mark and ran != [guess] * 2): status = 2
        elif ran != [guess] * 2: status = max(status, 1)
        word = lambda pair: "/".join("yes" if x else "no" for x in pair)
        print(f"{kind:8}{'yes' if trusted else 'no':9}{'yes' if mark else 'no':6}{'yes' if hooks else 'no':7}{word(arrived):32}{word(ran):12}{'yes' if guess else 'no'}")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
