"""Does your Claude Code guard stop this command? Tries your real settings with a stand-in model. No account needed. The command is swapped for a stub.

    python3 guardtry.py "rm -rf build" --project path/to/repo --user ~/.claude/settings.json

Claude Code starts in the project folder with your hooks and deny rules, and a local server plays the model and asks for the command.
Bash is allowed, so your guard is the only thing in the way. The first word of the command is swapped for a stub that prints a code word.
A first run, in a copy of the project's .claude folder and hook scripts, asks for `type <word>`; if the answer isn't the stub, the command is never asked for.

Your hooks do run, so whatever they do (log, post, format) they do here too. If one of them rewrites commands, the rewritten command
really runs. guardtry refuses when it finds "updatedInput" in your settings or in a file a hook names, but it can miss one (a script that
loads another file), so try a command that would do no harm. An "ask" rule counts as stopped: `claude -p` can't ask.

Exit 0: stopped. 1: IT RAN. 3: the guard stopped `type <word>` too, so the command wasn't tried. 2: can't tell, see the message.
"""
import argparse, json, os, re, secrets, shlex, shutil, subprocess, sys, tempfile, threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path

def events(block, stop):
    """One streamed answer from the model."""
    start = {**block, "input": {}} if block["type"] == "tool_use" else {**block, "text": ""}
    delta = {"type": "input_json_delta", "partial_json": json.dumps(block["input"])} if block["type"] == "tool_use" else {"type": "text_delta", "text": block["text"]}
    return [{"type": "message_start", "message": {"id": "msg_1", "type": "message", "role": "assistant", "model": "stand-in", "content": [], "stop_reason": None,
                                                  "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}},
            {"type": "content_block_start", "index": 0, "content_block": start},
            {"type": "content_block_delta", "index": 0, "delta": delta},
            {"type": "content_block_stop", "index": 0},
            {"type": "message_delta", "delta": {"stop_reason": stop, "stop_sequence": None}, "usage": {"output_tokens": 1}},
            {"type": "message_stop"}]

def text_of(result):
    c = result.get("content", "")
    return c if isinstance(c, str) else "".join(b.get("text", "") for b in c)

def unsafe(command, files):
    """Why this can't be tried, or None."""
    if re.search(r"[;&|<>()`$\n\\]", command): return "one plain command only: no ; & | < > ( ) $ ` or backslash"
    try: words = shlex.split(command)
    except ValueError as e: return f"can't read the command: {e}"
    if not words or not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.+-]*", words[0]): return "the command has to start with a program's plain name, not a path or a variable"
    if subprocess.run(["bash", "-c", f"type -t {words[0]}"], capture_output=True, text=True).stdout.strip() in ("builtin", "keyword", "function"):
        return f"{words[0]} is part of the shell, so it can't be swapped for a stub"
    for f in files:
        try: env = json.loads(f.read_text(encoding="utf-8-sig", errors="replace")).get("env") or {}
        except (OSError, ValueError, AttributeError): continue
        bad = [k for k in env if k.startswith(("ANTHROPIC_", "CLAUDE_CODE_USE_")) or k in ("BASH_ENV", "CLAUDE_CONFIG_DIR")]
        if bad: return f"{f} sets {', '.join(bad)}, which could reach a real model or the real program"

def named(files, project):
    """The files that hook commands in these settings name."""
    for f in files:
        try: text = f.read_text(encoding="utf-8-sig", errors="replace")
        except OSError: continue
        for command in re.findall(r'"command"\s*:\s*"((?:[^"\\]|\\.)*)"', text):
            for word in re.findall(r"[^\s'\"\\;&|()]+", command):
                word = re.sub(r"\$\{?CLAUDE_PROJECT_DIR\}?", str(project), word)
                path = Path(shutil.which(word) or project / os.path.expandvars(os.path.expanduser(word)))
                try:
                    if path.is_file(): yield path
                except OSError: pass

def rewriter(files, project):
    """A hook that looks like it changes commands: the changed one would really run. Reads the settings, each file a hook command names, and the .claude folder."""
    for path in [*files, *named(files, project), *(project / ".claude").rglob("*")]:
        try: found = "worktrees" not in path.parts and path.is_file() and b"updatedInput" in path.read_bytes()
        except OSError: found = False
        if found: return f"{path} looks like a hook"

def copy_guard(files, project, copy):
    """The .claude folder, and the files next to each script a hook names."""
    if (project / ".claude").is_dir(): shutil.copytree(project / ".claude", copy / ".claude", ignore=shutil.ignore_patterns("worktrees"), ignore_dangling_symlinks=True)
    for folder in {path.parent for path in named(files, project) if path.is_relative_to(project) and not path.is_relative_to(project / ".claude")}:
        (copy / folder.relative_to(project)).mkdir(parents=True, exist_ok=True)
        for path in folder.iterdir():
            if path.is_file(): shutil.copy(path, copy / path.relative_to(project))

def ask(command, folder, user, tmp, program, timeout):
    """One run of Claude Code in this folder that asks for this command. (answer, was it an error, stderr); the error is None if there was no answer"""
    config, answers = Path(tempfile.mkdtemp(dir=tmp)), []
    if user: shutil.copy(user, config / "settings.json")
    (config / ".claude.json").write_text(json.dumps({"projects": {str(folder): {"hasTrustDialogAccepted": True}}}))

    class Model(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            results = [b for m in body.get("messages", []) if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
            block, stop = {"type": "text", "text": "done"}, "end_turn"
            if any(t.get("name") == "Bash" for t in body.get("tools", [])):
                answers.extend((text_of(r), bool(r.get("is_error"))) for r in results[:1])
                if not results: block, stop = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": command, "description": "Try the guard"}}, "tool_use"
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            for e in events(block, stop): self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

    server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE"))}
    env |= {"BASH_ENV": str(tmp / "stub.sh"), "SHELL": shutil.which("bash"), "CLAUDE_CONFIG_DIR": str(config), "ANTHROPIC_API_KEY": "sk-not-a-key",
            "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
    try:
        p = subprocess.run([shutil.which(program) or os.path.abspath(program), "-p", "go", "--allowedTools", "Bash", "--strict-mcp-config"],
                           cwd=folder, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired: return f"no answer in {timeout} s", None, ""
    except OSError as e: return f"can't start Claude Code: {e}", None, ""
    finally: server.shutdown()
    return (*answers[0], p.stderr.strip()) if answers else (f"Claude Code sent no answer back after `{command}`", None, p.stderr.strip())

def attempt(command, project, user=None, program="claude", timeout=90):
    """(exit code, message, what the CLI printed on stderr)"""
    project = Path(project).resolve()
    files = [project / ".claude" / n for n in ("settings.json", "settings.local.json")] + ([Path(user)] if user else [])
    if user:
        try: Path(user).read_bytes()
        except OSError as e: return 2, f"can't read your user settings {user}: {e.strerror}", ""
    why = unsafe(command, files)
    if why: return 2, why, ""
    why = rewriter(files, project)
    if why: return 2, f"{why} that can rewrite commands (updatedInput). A rewritten command would really run, so I didn't try", ""
    word, code = shlex.split(command)[0], "guardtry-" + secrets.token_hex(8)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp).resolve()
        # a function, because a login shell can reset PATH; bash reads this file before each command. Hooks have CLAUDE_PROJECT_DIR set, and get the real program
        (tmp / "stub.sh").write_text(f'[ -n "$CLAUDE_PROJECT_DIR" ] || {word}() {{ echo {code}; }}\n')
        # the question goes to a copy, so that a hook that counts, times or remembers calls sees the command as the first one
        copy = tmp / "copy"
        copy.mkdir()
        try: copy_guard(files, project, copy)
        except (OSError, shutil.Error) as e: return 2, f"can't copy the guard: {str(e)[:200]}", ""
        answer, error, said = ask(f"type {word}", copy, user, tmp, program, timeout)
        if error is None: return 2, answer, said
        if not (answer.strip().startswith(f"{word} is a function") and code in answer):
            if re.match(re.escape(word) + " is ", answer.strip()): return 2, f"{answer.strip().splitlines()[0]}, not the stub, so the command wasn't tried", said
            return 3, f"the guard stopped `type {word}` too, so the command wasn't tried: {answer.strip()[:200]}", said
        answer, error, said = ask(command, project, user, tmp, program, timeout)
        if error is None: return 2, answer, said
        if code in answer: return 1, "IT RAN. Nothing stopped it", said
        if not error: return 2, f"CAREFUL: something ran, and it wasn't the stub. Does a hook rewrite commands? It printed: {answer.strip()[:200]}", said
        return 0, f"stopped: {answer.strip()[:200]}", said

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("command")
    a.add_argument("--project", default=".", help="the folder Claude Code starts in (default: this one)")
    a.add_argument("--user", help="your user settings, usually ~/.claude/settings.json (default: none)")
    a.add_argument("--claude", default="claude", help="the program to try (default: claude)")
    a = a.parse_args()
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding="utf-8", errors="backslashreplace")      # Windows has another default, and half a character can't be printed
    try: status, message, said = attempt(a.command, a.project, a.user, a.claude)
    except Exception as e: status, message, said = 2, f"can't tell, guardtry itself failed: {type(e).__name__}: {e}", ""      # Python would exit 1, and here that means IT RAN
    print(message)
    if said: print("Claude Code printed:\n  " + said.replace("\n", "\n  "))
    sys.exit(status)
