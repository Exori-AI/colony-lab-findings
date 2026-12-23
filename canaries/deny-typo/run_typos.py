"""A deny rule in settings.json with a small mistake: does it still block, and does anything say so? No model or account needed.

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_typos.py package/claude          # the table
    python3 run_typos.py package/claude --raw    # and what the CLI printed, once per case
    python3 run_typos.py package/claude doctor   # round 2: the same files, does `claude doctor` name the mistake?

A local server plays the model and asks for one Bash call, `touch made`. The rule is meant to stop it. Each case runs with
`claude -p` twice, once with text output and once with stream-json. "told" means the CLI printed something that it doesn't
print with a correct rule. Exit 0 if each row matched its guess, 1 if not, 2 if a run never got to the command.
"""
import json, os, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hook-block"))
from run_cases import events

def deny(*rules): return json.dumps({"permissions": {"deny": list(rules)}})
RIGHT = "Bash(touch *)"
# name: (settings.json, my guesses for 2.1.357: what the command does, told in text output, told in stream-json)
CASES = {
    "correct rule": (deny(RIGHT), "blocked", "-", "-"),
    "no rule at all": ("{}", "runs", "-", "-"),
    "bash(touch *)": (deny("bash(touch *)"), "runs", "told", "-"),
    "Bsh(touch *)": (deny("Bsh(touch *)"), "runs", "told", "-"),
    "Bash (touch *)": (deny("Bash (touch *)"), "runs", "told", "-"),
    "Bash(touch *": (deny("Bash(touch *"), "runs", "told", "-"),
    "Bash[touch *]": (deny("Bash[touch *]"), "runs", "told", "-"),
    "touch *": (deny("touch *"), "runs", "-", "-"),
    "Bash(Touch *)": (deny("Bash(Touch *)"), "runs", "-", "-"),
    "Bash(touch)": (deny("Bash(touch)"), "runs", "-", "-"),
    "Bash(touch*)": (deny("Bash(touch*)"), "blocked", "-", "-"),
    "Bash('touch *')": (deny("Bash('touch *')"), "runs", "-", "-"),
    'key "denied"': (json.dumps({"permissions": {"denied": [RIGHT]}}), "runs", "-", "-"),
    'key "Deny"': (json.dumps({"permissions": {"Deny": [RIGHT]}}), "runs", "-", "-"),
    'key "permission"': (json.dumps({"permission": {"deny": [RIGHT]}}), "runs", "-", "-"),
    '"deny" outside "permissions"': (json.dumps({"deny": [RIGHT]}), "runs", "-", "-"),
    "text, not a list": (json.dumps({"permissions": {"deny": RIGHT}}), "runs", "told", "-"),
    "comma after the last item": ('{"permissions": {"deny": ["Bash(touch *)",]}}', "runs", "told", "-"),
    "correct rule + Bash(ls *": (deny(RIGHT, "Bash(ls *"), "blocked", "told", "-"),
    'correct rule + "enabled": "true"': (json.dumps({"permissions": {"deny": [RIGHT]}, "sandbox": {"enabled": "true"}}), "runs", "told", "-"),
}

def run(program, settings, output, allow=("--allowedTools", "Bash"), project=None):
    with tempfile.TemporaryDirectory() as home:
        home, asked = Path(home), []

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                results = [b for m in body.get("messages", []) if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
                asked.extend(results[-1:])
                if any(t.get("name") == "Bash" for t in body.get("tools", [])) and not results:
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
        (home / "config" / "settings.json").write_text(settings)
        if project:
            (home / "work" / ".claude").mkdir()
            (home / "work" / ".claude" / "settings.json").write_text(project)
            (home / "config" / ".claude.json").write_text(json.dumps({"projects": {str(home / "work"): {"hasTrustDialogAccepted": True}}}))
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
        flags = ["--output-format", "stream-json", "--verbose"] if output == "stream-json" else []
        p = subprocess.run([os.path.abspath(program), "-p", "go", *allow, *flags],
                           cwd=home / "work", env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=50)
        server.shutdown()
        words = ("deny", "malformed", "skipped", "typo", "did not load", "invalid")
        said = [l for l in p.stderr.splitlines() if l.strip()]
        # a refusal of the command itself isn't a warning about the rule
        said += [l for l in p.stdout.splitlines() if output == "stream-json" and '"tool_result"' not in l and '"result"' not in l and any(w in l.lower() for w in words)]
        return {"does": ("runs" if (home / "work" / "made").exists() else "blocked") if asked else "never asked", "code": p.returncode,
                "said": [l.replace(str(home), "~") for l in said]}

def doctor(program):
    """Round 2. My guess: `claude doctor` names the mistake exactly where text mode did in round 1, and stays quiet on the other eight."""
    status, lines = 0, {}
    for name, (settings, _, _, _) in CASES.items():
        with tempfile.TemporaryDirectory() as home:
            home = Path(home)
            (home / "config").mkdir()
            (home / "work").mkdir()
            (home / "config" / "settings.json").write_text(settings)
            env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key",
                   "ANTHROPIC_BASE_URL": "http://127.0.0.1:9", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
            p = subprocess.run([os.path.abspath(program), "doctor"], cwd=home / "work", env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=50)
            lines[name] = (p.returncode, [l.rstrip().replace(str(home), "~") for l in (p.stdout + p.stderr).splitlines() if l.strip()])
    usual = lines["correct rule"][1]
    print("with a correct rule:", *usual, sep="\n      ")
    for name, (code, said) in lines.items():
        new = [l for l in said if l not in usual]
        guess = "told" if name in TOLD_IN_ROUND_1 else "-"
        status = max(status, int(("told" if new else "-") != guess))
        print(f"{name:34} {'told' if new else '-':6} exit {code}{'' if ('told' if new else '-') == guess else '   WRONG GUESS: ' + guess}")
        for l in new: print("      " + l)
    return status

TOLD_IN_ROUND_1 = {"bash(touch *)", "Bsh(touch *)", "Bash (touch *)", "Bash(touch *", "touch *", "text, not a list", "comma after the last item",
                   "correct rule + Bash(ls *", 'correct rule + "enabled": "true"'}

def main(program, raw):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    jobs = [(name, output) for name in CASES for output in ("text", "stream-json")]
    with ThreadPoolExecutor(4) as pool:
        got = dict(zip(jobs, pool.map(lambda j: run(program, CASES[j[0]][0], j[1]), jobs)))
    usual = {o: set(got["correct rule", o]["said"]) for o in ("text", "stream-json")}
    print(f"{'the mistake':34} {'the command':12} {'text':6} {'json':6} exit")
    status = 0
    for name, (_, *guess) in CASES.items():
        t, j = got[name, "text"], got[name, "stream-json"]
        new = {o: [l for l in got[name, o]["said"] if l not in usual[o]] for o in usual}
        does = t["does"] if t["does"] == j["does"] else f"{t['does']}/{j['does']}"
        row = [does, "told" if new["text"] else "-", "told" if new["stream-json"] else "-"]
        status = 2 if "never" in does else max(status, int(row != guess))
        wrong = "" if row == guess else "   WRONG GUESS: " + " ".join(guess)
        print(f"{name:34} {row[0]:12} {row[1]:6} {row[2]:6} {t['code']}/{j['code']}{wrong}")
        if raw:
            for o in usual:
                for l in new[o]: print(f"      {o}: {l}")
    if raw: print("printed with a correct rule too:", {o: sorted(s) for o, s in usual.items()})
    return status

if __name__ == "__main__":
    sys.exit(doctor(sys.argv[1]) if "doctor" in sys.argv else main(sys.argv[1], "--raw" in sys.argv))
