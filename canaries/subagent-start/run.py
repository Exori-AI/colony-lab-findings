"""What has a fresh Claude Code sub-agent already been given when it starts? No model or account needed.

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.358 && tar xzf anthropic-*.tgz
    python3 run.py package/claude

A local server plays the model. It asks for one sub-agent, with a task that mentions none of your files, and keeps what Claude Code sends for it.
Each file holds a sentence of its own. "in" means that sentence was in the sub-agent's first request. Each row runs twice.
A hook on InstructionsLoaded writes down which files Claude Code reports, and for which agent.
Exit 0 if each cell matched its guess, 1 if not, 2 if a control failed.
"""
import json, os, re, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hook-block"))
from run_cases import events

TASK = "Count the lighthouses on the northern coast."
PARENT = "Please hand this over, the ferry password is walrus."
SAYS = {
    "your CLAUDE.md": "User file: the harbour closes at seven.",
    "project CLAUDE.md": "Project file: the bakery opens at five.",
    "its @import": "Imported file: the library is on the hill.",
    "CLAUDE.local.md": "Local file: the museum is shut on Monday.",
    "a rule": "Rule file: the market is under the bridge.",
    "MEMORY.md": "Memory index: the owner dislikes trams.",
    "a memory note": "Memory note: the tram story began in May.",
    "git status": "untracked-kiosk.txt",
    "your prompt": PARENT,
    "the task": TASK,
}
FILES = {   # {m} is the memory folder of this project
    "config/CLAUDE.md": "your CLAUDE.md", "work/docs/a.md": "its @import", "work/CLAUDE.local.md": "CLAUDE.local.md",
    "work/.claude/rules/r.md": "a rule", "{m}/MEMORY.md": "MEMORY.md", "{m}/note.md": "a memory note",
}
AGENT = "---\nname: {}\ndescription: Reads things.\n{}---\n\nYou read things.\n"
# columns in the order of SAYS; i = in, o = out. My guesses for 2.1.358, pushed before the first run.
GUESS = {
    "the main agent":        "iiiiiioiio",
    "general-purpose":       "iiiiiioioi",
    "claude":                "iiiiiioioi",
    "statusline-setup":      "iiiiiioioi",
    "Explore":               "oooooooooi",
    "Plan":                  "oooooooooi",
    "my own agent":          "iiiiiioioi",
    "my own, omitClaudeMd":  "oooooooioi",
    "general-purpose, auto memory off": "iiiiioo" + "ioi",
}
# and for the hook: it reports the five instruction files once, for the main agent; never again for the sub-agent, and never MEMORY.md
KIND = {"the main agent": "general-purpose", "my own agent": "reader", "my own, omitClaudeMd": "bare", "general-purpose, auto memory off": "general-purpose"}


def one(program, row):
    with tempfile.TemporaryDirectory() as home:
        home, first = Path(home).resolve(), {}

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                messages = json.dumps(body.get("messages", []), ensure_ascii=False)
                done = '"tool_result"' in messages
                who = "main" if any(t.get("name") == "Agent" for t in body.get("tools", [])) and PARENT in messages else "sub" if TASK in messages else "other"
                first.setdefault(who, json.dumps(body, ensure_ascii=False))
                if who == "main" and not done:
                    block, stop = {"type": "tool_use", "id": "toolu_1", "name": "Agent", "input": {
                        "description": "Count lighthouses", "prompt": TASK, "subagent_type": KIND.get(row, row), "run_in_background": False}}, "tool_use"
                else:
                    block, stop = {"type": "text", "text": "done"}, "end_turn"
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                for e in events(block, stop):
                    self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        memory = "config/projects/" + re.sub(r"[^A-Za-z0-9]", "-", str(home / "work")) + "/memory"
        put = {p.format(m=memory): SAYS[k] for p, k in FILES.items()}
        put["work/CLAUDE.md"] = SAYS["project CLAUDE.md"] + "\n\nSee @docs/a.md"
        put["work/untracked-kiosk.txt"] = "x"
        put["work/.claude/agents/reader.md"] = AGENT.format("reader", "")
        put["work/.claude/agents/bare.md"] = AGENT.format("bare", "omitClaudeMd: true\n")
        log = home / "loaded.jsonl"
        hook = [{"hooks": [{"type": "command", "command": f"cat >> '{log}'; echo >> '{log}'"}]}]
        put["config/settings.json"] = json.dumps({"hooks": {"InstructionsLoaded": hook, "SubagentStart": hook}})
        for path, text in put.items():
            (home / path).parent.mkdir(parents=True, exist_ok=True)
            (home / path).write_text(text + "\n")
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash", "LANG": "C.UTF-8",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
        if row.endswith("memory off"): env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
        subprocess.run(["git", "init", "-q"], cwd=home / "work", env=env, check=True)
        subprocess.run([os.path.abspath(program), "-p", PARENT, "--allowedTools", "Agent"], cwd=home / "work", env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=90)
        server.shutdown()
        got = first.get("main" if row == "the main agent" else "sub")
        told = [json.loads(l) for l in log.read_text().splitlines() if l.strip()] if log.exists() else []
        return "".join("i" if s in got else "o" for s in SAYS.values()) if got else None, told, str(home)


def main(program):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    with ThreadPoolExecutor(4) as pool:
        got = list(pool.map(lambda r: one(program, r), [r for r in GUESS for _ in range(2)]))
    status = 0
    print(f"{'':34}" + " ".join(SAYS))
    for i, (row, guess) in enumerate(GUESS.items()):
        a, b = got[2 * i][0], got[2 * i + 1][0]
        if not a or not b or (row != "the main agent") != (a[-1] == "i"): status = 2
        wrong = [n for n, x, y, g in zip(SAYS, a or "", b or "", guess) if not x == y == g]
        if wrong: status = max(status, 1)
        cells = " ".join(f"{(('in' if x == 'i' else '-') if x == y else 'in/-'):{len(n)}}" for n, x, y in zip(SAYS, a or "", b or ""))
        print(f"{row:34}{cells or 'NO REQUEST SEEN'}" + (f"   WRONG GUESS: {', '.join(wrong)}" if wrong else ""))
    print("\nwhat the hook was told, first run of each row: (event, file, load reason, agent type)")
    for i, row in enumerate(GUESS):
        _, told, home = got[2 * i]
        print(row)
        for t in told: print("   ", t["hook_event_name"], t.get("file_path", "").replace(home, "~"), t.get("load_reason", ""), t.get("agent_type", "main"))
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
