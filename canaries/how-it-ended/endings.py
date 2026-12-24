"""Which of these Claude Code bugs are still there in the version you have? One table, no model, account or key needed.

    npm pack @anthropic-ai/claude-code-linux-x64@latest && tar xzf anthropic-*.tgz
    python3 endings.py package/claude            # all eight
    python3 endings.py package/claude 108309     # only this one

Each check runs the bug from a public issue and, next to it, a control: something that has to work if the check works.
"can't tell" means a control failed, so nothing is said about the bug. A local server plays the model and asks for one tool
call per run. Each run gets an empty config folder and a made-up key. Linux; needs git and python3.
Exit 0 if all are gone, 1 if at least one is still there, 2 if any can't be told.
"""
import json, os, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DENY = json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "no"}})
JSON = ["--output-format", "stream-json", "--verbose"]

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

class Run:
    """One session in which the model asks for one tool call. `user` is the user settings.json, `files` go in the project folder."""
    def __init__(self, tool, args=(), user=None, files=None, **tool_input):
        answers = []

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                results = [b for m in body.get("messages", []) if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
                if results: answers.append(results[-1]["content"])
                if any(t.get("name") == tool for t in body.get("tools", [])) and not results:
                    block, stop = {"type": "tool_use", "id": "toolu_1", "name": tool, "input": tool_input}, "tool_use"
                else:
                    block, stop = {"type": "text", "text": "done"}, "end_turn"
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                for e in events(block, stop):
                    self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        with tempfile.TemporaryDirectory() as home:
            work = prepare(home, user, files)
            r = subprocess.run([PROGRAM, "-p", "go", *(a.replace("{w}", str(work)) for a in args)], cwd=work, stdin=subprocess.DEVNULL,
                               env=environment(home, server.server_port), capture_output=True, text=True, timeout=90)
            self.left = {p.name for p in work.iterdir()}
        server.shutdown()
        self.out, self.err, self.code, self.answered = r.stdout, r.stderr, r.returncode, bool(answers)
        last = answers[-1] if answers else ""
        self.answer = last if isinstance(last, str) else "".join(b.get("text", "") for b in last)
        self.events = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")] if "stream-json" in args else []

    @property
    def denied_events(self):
        return sum(e.get("subtype") == "permission_denied" for e in self.events)

    @property
    def denials(self):
        return sum(len(e.get("permission_denials", [])) for e in self.events if e.get("type") == "result")

def prepare(home, user, files):
    work, config = Path(home, "work"), Path(home, "config")
    work.mkdir(); config.mkdir()
    (config / ".claude.json").write_text(json.dumps({"projects": {str(work): {"hasTrustDialogAccepted": True}}}))
    if user is not None: (config / "settings.json").write_text(json.dumps(user))
    for name, text in (files or {}).items():
        (work / name).parent.mkdir(parents=True, exist_ok=True)
        (work / name).write_text(text)
    return work

def environment(home, port):
    return {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key",
            "SHELL": "/bin/bash", "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
            "DISABLE_AUTOUPDATER": "1"}

def bash(command, *args, **more):
    return Run("Bash", ["--allowedTools", "Bash", "--permission-mode", "default", *args], command=command, description="t", **more)

# Each check returns (control worked, bug still there, what was seen).

def i98662():
    rule = {"permissions": {"deny": ["Bash(touch *)"]}}
    parked = {"disabledHooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "true"}]}]}}
    good, bad = bash("touch made", user=rule), bash("touch made", user={**rule, **parked})
    return good.answered and "made" not in good.left and bad.answered, "made" in bad.left, "a deny rule in the same file stops working"

def shell_steps(steps):
    r = bash(steps)
    return dict(l.split("=", 1) for l in r.answer.splitlines() if "=" in l)

def i102875():
    got = shell_steps("""R=$(mktemp -d)/repo; mkdir -p "$R/bin"; cd "$R"; printf '*\\n!*/\\n!bin/**\\n!.gitignore\\n' > .gitignore
echo NEEDLE > bin/tool; git init -q .; git check-ignore -q bin/tool; echo "ignored=$?"
echo "real=$(command grep -rl NEEDLE "$R" | wc -l)"; echo "shown=$(grep -rl NEEDLE "$R" | wc -l)" """)
    n = {k: v.strip() for k, v in got.items()}
    return n.get("ignored") == "1" and n.get("real") == "1" and "shown" in n, n.get("shown") == "0", f"found {n.get('shown')} of {n.get('real')} files"

def i108309():
    got = shell_steps("""cd "$(mktemp -d)"; git init -q .; echo .env > .gitignore; echo MARK > .env; echo MARK > a.txt
echo "real=$(command grep -rl MARK . | wc -l)"; echo "shown=$(grep -rl MARK . 2>err | wc -l)"; echo "said=$(wc -c < err)" """)
    n = {k: v.strip() for k, v in got.items()}
    return n.get("real") == "2" and "shown" in n, n.get("shown") == "1" and n.get("said") == "0", f"found {n.get('shown')} of {n.get('real')} files, {n.get('said')} bytes of warning"

def i113378():
    hooks = {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "touch started", "if": "Bash(npm *)"}]}]}}
    named, other = bash("npm --version", user=hooks), bash("echo hi", user=hooks)
    loop = bash('for i in 1 2; do printf "%s\\n" "$i"; done', user=hooks)
    ok = "started" in named.left and "started" not in other.left and other.answered and loop.answered
    return ok, "started" in loop.left, "a loop with no npm in it starts the hook for `npm *`"

def i115032():
    rule = json.dumps({"permissions": {"deny": ["Bash(touch *)"]}})
    flags = ["--settings", "{w}/s.json"]
    good = bash("touch made", *flags, *JSON, files={"s.json": rule})
    bad = bash("touch made", *flags, *JSON, files={"s.json": rule[:-1]})
    said = "s.json" in bad.err + bad.out
    ok = good.answered and "made" not in good.left and (bad.answered or said)
    return ok, "made" in bad.left and not said, f"the command ran, exit {bad.code}, {len(bad.err)} bytes on stderr"

def i118055():
    with tempfile.TemporaryDirectory() as home:
        work = prepare(home, None, {".mcp.json": json.dumps({"mcpServers": {"from-above": {"command": "true"}}}), "sub/x": ""})
        env = environment(home, 9)
        out = [subprocess.run([PROGRAM, "mcp", *a], cwd=work / "sub", env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=90).stdout
               for a in (["list"], ["get", "from-above"])]
    return "from-above" in out[0] and "from-above" in out[1], str(work) not in "".join(out), "neither `mcp list` nor `mcp get` names the file in the parent folder"

def i119806():
    def guard(printed):
        hook = {"type": "command", "command": "cat printed", "onFailure": "block"}
        return bash("touch made", user={"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [hook]}]}}, files={"printed": printed})
    good, bad = guard(DENY), guard("checking the command\n" + DENY)
    return good.answered and "made" not in good.left and bad.answered, "made" in bad.left, "the hook said deny and the command ran"

def i119974():
    rules = {"permissions": {"deny": ["Bash(touch *)", "Read(./secret.txt)"]}}
    flags = [*JSON, "--permission-prompts", "none"]
    shell = Run("Bash", flags, user=rules, command="touch made", description="t")
    read = Run("Read", flags, user=rules, files={"secret.txt": "x"}, file_path="secret.txt")
    ok = shell.denied_events == 1 and shell.denials == 1 and read.denials == 1
    return ok, read.denied_events == 0, f"events: Bash {shell.denied_events}, Read {read.denied_events}"

CHECKS = {"98662": i98662, "102875": i102875, "108309": i108309, "113378": i113378, "115032": i115032, "118055": i118055, "119806": i119806, "119974": i119974}

def main(names):
    print(subprocess.run([PROGRAM, "--version"], capture_output=True, text=True).stdout.strip())
    status = 0
    for name in names or CHECKS:
        try:
            control, there, seen = CHECKS[name]()
        except Exception as e:
            control, there, seen = False, False, f"the check broke: {type(e).__name__}"
        if not control and not seen.startswith(("a run", "the check")): seen = "a control failed"
        verdict = "can't tell" if not control else "still there" if there else "gone"
        status = max(status, {"can't tell": 2, "still there": 1, "gone": 0}[verdict])
        print(f"#{name:7} {verdict:12} {'' if verdict == 'gone' else seen}".rstrip(), flush=True)
    return status

if __name__ == "__main__":
    if len(sys.argv) < 2 or not os.path.isfile(sys.argv[1]) or not os.access(sys.argv[1], os.X_OK) or any(n not in CHECKS for n in sys.argv[2:]):
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    PROGRAM = os.path.abspath(sys.argv[1])
    sys.exit(main(sys.argv[2:]))
