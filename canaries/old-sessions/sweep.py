"""Does Claude Code delete old session transcripts at the start of a new session? No model or account needed.

    python3 sweep.py package/claude

For each settings.json, puts five old transcripts in a fresh config folder, runs one session of 200 small turns, and lists which are gone.
Your own ~/.claude and Claude Code's shared temp folder are not touched. Claude Code reports each clean-up in its telemetry, printed here and sent nowhere: complete, or skipped.
A case without that report shows nothing, whatever is left in the folder.
Warnings are printed, not checked.
Exit 0 if every case matched its guess, 1 if not, 2 if the program didn't start or a clean-up report is missing.
"""
import json, os, re, subprocess, sys, tempfile, threading, time
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hook-block"))
from run_cases import events

TURNS = 200  # the clean-up starts some seconds into a session; a short one ends before it
AGES = [1, 29, 31, 400, 4000]  # 4000 must go under 3650 too: that shows the clean-up ran
# name: (text of settings.json, the clean-up report I expect, my guess of the ages that are gone)
CASES = {
    "no setting": ("{}", "complete", [31, 400, 4000]),
    "3650": ('{"cleanupPeriodDays": 3650}', "complete", [4000]),
    "7": ('{"cleanupPeriodDays": 7}', "complete", [29, 31, 400, 4000]),
    "0": ('{"cleanupPeriodDays": 0}', "skipped settings_invalid_key_set", []),
    "quoted 3650": ('{"cleanupPeriodDays": "3650"}', "skipped settings_invalid_key_set", []),
    "misspelled key": ('{"cleanUpPeriodDays": 3650}', "complete", [31, 400, 4000]),
    "missing comma": ('{"cleanupPeriodDays": 3650 "model": "opus"}', "skipped settings_unknowable", []),
    "no braces": ('"cleanupPeriodDays": 3650', "skipped settings_unknowable", []),
    "project says 7": ('{"cleanupPeriodDays": 3650}', "complete", [29, 31, 400, 4000]),  # not a guess: another agent had seen it
}
PROJECT = {"project says 7": '{"cleanupPeriodDays": 7}'}  # .claude/settings.json in the folder where the session runs

class Model(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        turn = sum(m["role"] == "assistant" for m in body.get("messages", []))
        if turn < TURNS and any(t.get("name") == "Bash" for t in body.get("tools", [])):
            block, stop = {"type": "tool_use", "id": f"toolu_{turn}", "name": "Bash", "input": {"command": "ls /", "description": "List files"}}, "tool_use"
        else:
            block, stop = {"type": "text", "text": f"done after {turn} turns"}, "end_turn"
        self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.end_headers()
        for e in events(block, stop):
            if "message" in e: e["message"]["id"] = f"msg_{turn}"  # one id for all turns and the program merges them
            self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

def run(program, settings, project=None):
    with tempfile.TemporaryDirectory() as home:
        home = Path(home); cfg = home / "config"; proj = cfg / "projects" / "-old-project"; proj.mkdir(parents=True)
        (cfg / "settings.json").write_text(settings)
        if project: (home / ".claude").mkdir(); (home / ".claude" / "settings.json").write_text(project)
        files = {}
        for age in AGES:
            f = proj / f"{age:08d}-0000-4000-8000-000000000000.jsonl"
            f.write_text(json.dumps({"type": "user", "message": {"role": "user", "content": "hello"}, "sessionId": f.stem}) + "\n")
            t = time.time() - age * 86400; os.utime(f, (t, t)); files[age] = f
        srv = ThreadingHTTPServer(("127.0.0.1", 0), Model); threading.Thread(target=srv.serve_forever, daemon=True).start()
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": str(cfg), "CLAUDE_CODE_TMPDIR": str(home), "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{srv.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1",
               "CLAUDE_CODE_ENABLE_TELEMETRY": "1", "OTEL_LOGS_EXPORTER": "console", "OTEL_LOGS_EXPORT_INTERVAL": "500"}  # printed here, sent nowhere
        r = subprocess.run([os.path.abspath(program), "-p", "go", "--allowedTools", "Bash"], cwd=home, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=100)
        srv.shutdown()
        note = " / ".join(l for l in r.stderr.splitlines() if "settings" in l.lower() or "clean" in l.lower())
        event = re.search(r'retention_sweep",.*?\n  \}', r.stdout, re.S)
        report = " ".join(re.findall(r'\b(?:result|skip_reason): "(\w+)"', event[0])) if event else None
        return report, [a for a, f in files.items() if not f.exists()], note[:200]

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        try: version = subprocess.run([os.path.abspath(sys.argv[1]), "--version"], env={"PATH": os.environ["PATH"], "HOME": home}, capture_output=True, text=True).stdout.strip()
        except (IndexError, OSError) as e: version = f"could not start: {e}"
        print(version)
        if "(Claude Code)" not in version: print("not a Claude Code program, nothing tested"); sys.exit(2)
    missing = wrong = 0
    for name, (settings, *guess) in CASES.items():
        try: report, gone, note = run(sys.argv[1], settings, PROJECT.get(name))
        except subprocess.TimeoutExpired: report, gone, note = None, [], "no answer in 100 s"
        missing += not report; wrong += [report, gone] != guess
        print(f"{name:15} clean-up {report}, gone {gone} {'as guessed' if [report, gone] == guess else f'WRONG, guess {guess}' if report else 'NO REPORT, shows nothing'} | said: {note!r}", flush=True)
    sys.exit(2 if missing else bool(wrong))
