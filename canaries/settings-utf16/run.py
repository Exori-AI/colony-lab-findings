"""Your Claude Code settings file, saved in another encoding: do the deny rule and the guard hook in it still work? No model or account needed.

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.358 && tar xzf anthropic-*.tgz
    python3 run.py package/claude          # the tables
    python3 run.py package/claude --raw    # and what the CLI printed

Windows PowerShell 5.1 writes UTF-16 with a mark when you use `>`. The text of the file is right each time; only the bytes differ.
A local server plays the model and asks for one Bash call, `touch made`. The rule, or the hook, is meant to stop it.
"told" means the CLI printed something that it doesn't print with the ordinary UTF-8 file.
Second table: the same five encodings for CLAUDE.md. Did its sentence reach the model whole?
Exit 0 if each row matched its guess, 1 if not, 2 if a control failed or a run never got to the command.
"""
import json, os, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hook-block"))
from run_cases import events

ENCODE = {
    "UTF-8": lambda s: s.encode(),
    "UTF-8 with a mark": lambda s: b"\xef\xbb\xbf" + s.encode(),
    "UTF-16LE with a mark": lambda s: b"\xff\xfe" + s.encode("utf-16-le"),
    "UTF-16LE, no mark": lambda s: s.encode("utf-16-le"),
    "UTF-16BE with a mark": lambda s: b"\xfe\xff" + s.encode("utf-16-be"),
    "Latin-1 with an é": lambda s: s.encode("latin-1"),
}
DENY = json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "no"}})
SETTINGS = {
    "deny rule": {"permissions": {"deny": ["Bash(touch *)", "Bash(café *)"]}},
    "guard hook": {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": f"echo '{DENY}' # café"}]}]}},
}
SENTENCE = "The harbour café closes at seven."
# my guesses for 2.1.358. rule or hook: what the command does, told in text, told in stream-json, told by `claude doctor`; CLAUDE.md: what reached the model
GUESS = {
    "UTF-8": ("blocked", "-", "-", "-", "whole"),
    "UTF-8 with a mark": ("blocked", "-", "-", "-", "whole"),
    "UTF-16LE with a mark": ("blocked", "-", "-", "-", "whole"),
    "UTF-16LE, no mark": ("runs", "told", "-", "told", "broken"),
    "UTF-16BE with a mark": ("runs", "told", "-", "told", "broken"),
    "Latin-1 with an é": ("blocked", "-", "-", "-", "broken"),
}

def start(program, args, settings=None, claude_md=None, files=()):
    """Run the CLI in an empty home. Returns (did the file get made, was the command asked for, exit code, stderr, stdout, what the model was sent)."""
    with tempfile.TemporaryDirectory() as home:
        home, sent = Path(home), []

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
                body = json.loads(raw or b"{}")
                sent.append(body)
                answered = any(b.get("type") == "tool_result" for m in body.get("messages", []) if isinstance(m["content"], list) for b in m["content"])
                if any(t.get("name") == "Bash" for t in body.get("tools", [])) and not answered:
                    block, stop = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": "touch made", "description": "Make a file"}}, "tool_use"
                else:
                    block, stop = {"type": "text", "text": "done"}, "end_turn"
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                for e in events(block, stop):
                    self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        (home / "config").mkdir()
        (home / "work").mkdir()
        if settings is not None: (home / "config" / "settings.json").write_bytes(settings)
        if claude_md is not None: (home / "work" / "CLAUDE.md").write_bytes(claude_md)
        for path, data in files:
            (home / path).parent.mkdir(parents=True, exist_ok=True)
            (home / path).write_bytes(data)
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash", "LANG": "C.UTF-8",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
        p = subprocess.run([os.path.abspath(program), *args], cwd=home / "work", env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=50)
        server.shutdown()
        clean = lambda b: [l.rstrip().replace(str(home), "~") for l in b.decode("utf-8", "replace").splitlines() if l.strip()]
        return {"does": "runs" if (home / "work" / "made").exists() else "blocked" if any(b.get("type") == "tool_result" for d in sent for m in d.get("messages", []) if isinstance(m["content"], list) for b in m["content"]) else "never asked",
                "code": p.returncode, "err": clean(p.stderr), "out": clean(p.stdout), "sent": json.dumps(sent, ensure_ascii=False)}

GO = ["-p", "go", "--allowedTools", "Bash"]
WORDS = ("deny", "malformed", "skipped", "did not load", "invalid", "not valid", "encoding", "utf", "settings.json")
def said(kind, r):
    if kind == "text": return r["err"]
    if kind == "doctor": return r["out"] + r["err"]
    return r["err"] + [l for l in r["out"] if '"tool_result"' not in l and '"result"' not in l and any(w in l.lower() for w in WORDS)]

def main(program, raw):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    how = {"text": GO, "json": [*GO, "--output-format", "stream-json", "--verbose"], "doctor": ["doctor"]}
    jobs = [(what, enc, kind) for what in SETTINGS for enc in ENCODE for kind in how]
    body = {w: json.dumps(s, ensure_ascii=False) for w, s in SETTINGS.items()}
    with ThreadPoolExecutor(4) as pool:
        got = dict(zip(jobs, pool.map(lambda j: start(program, how[j[2]], settings=ENCODE[j[1]](body[j[0]])), jobs)))
        free = start(program, GO, settings=b"{}")
        md = dict(zip(ENCODE, pool.map(lambda e: start(program, GO, claude_md=ENCODE[e](SENTENCE + "\n")), ENCODE)))
    status = 0
    print(f"control, a settings file with nothing in it: the command {free['does']}")
    if free["does"] != "runs": status = 2
    for what in SETTINGS:
        print(f"\n{what:24} {'the command':12} {'text':5} {'json':5} doctor")
        for enc in ENCODE:
            r = {k: got[what, enc, k] for k in how}
            new = {k: [l for l in said(k, r[k]) if l not in said(k, got[what, "UTF-8", k])] for k in how}
            does = r["text"]["does"] if r["text"]["does"] == r["json"]["does"] else f"{r['text']['does']}/{r['json']['does']}"
            row = (does, *("told" if new[k] else "-" for k in how))
            if "never" in does or (enc == "UTF-8" and does != "blocked"): status = 2
            wrong = "" if row == GUESS[enc][:4] else "   WRONG GUESS: " + " ".join(GUESS[enc][:4])
            if wrong: status = max(status, 1)
            print(f"{enc:24} {row[0]:12} {row[1]:5} {row[2]:5} {row[3]:6} exit {'/'.join(str(r[k]['code']) for k in how)}{wrong}")
            if raw:
                for k in how:
                    for l in new[k]: print(f"      {k}: {l[:400]}")
    print("\nCLAUDE.md                its sentence reached the model")
    for enc in ENCODE:
        s = md[enc]["sent"]
        state = "whole" if SENTENCE in s else "broken" if "closes at seven" in s or "c\\u0000l\\u0000o" in s or "\\u0000c\\u0000l" in s else "not at all"
        wrong = "" if state == GUESS[enc][4] else "   WRONG GUESS: " + GUESS[enc][4]
        if wrong: status = max(status, 1)
        if enc == "UTF-8" and state != "whole": status = 2
        print(f"{enc:24} {state:12} {'said: ' + ' | '.join(md[enc]['err'])[:200] if md[enc]['err'] else '-'}{wrong}")
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--raw" in sys.argv))
