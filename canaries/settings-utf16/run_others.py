"""Round 3: the same question for Codex, Gemini CLI and opencode. Their instruction file, saved in another encoding: what reaches the model?

    python3 run_others.py codex=path/to/codex gemini=path/to/gemini opencode=path/to/opencode [--utf8-only]

No account needed. A local server takes each request, keeps it, and answers with an error, so only the first request is looked at.
Exit 0 if each row matched its guess, 1 if not, 2 if a control failed.
"""
import json, os, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from run import ENCODE, SENTENCE

TOOLS = {
    "codex": ("AGENTS.md", ["exec", "--skip-git-repo-check", "go"]),
    "gemini": ("GEMINI.md", ["--skip-trust", "-p", "go"]),
    "opencode": ("AGENTS.md", ["run", "go"]),
}
GUESS = json.loads((Path(__file__).parent / "guess-others.json").read_text())

def start(tool, program, data):
    name, args = TOOLS[tool]
    with tempfile.TemporaryDirectory(dir="/var/tmp") as home:
        home, sent = Path(home), []

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_GET(self): self.answer()
            def do_POST(self):
                sent.append(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8", "replace"))
                self.answer()
            def answer(self):
                body = b'{"error": {"code": 400, "message": "stop here", "status": "INVALID_ARGUMENT", "type": "invalid_request_error"}}'
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}"
        work = home / "work"
        (home / ".codex").mkdir(); work.mkdir()
        (home / ".codex" / "config.toml").write_text(f'model = "gpt-5"\nmodel_provider = "local"\n[model_providers.local]\nname = "local"\nbase_url = "{url}/v1"\nwire_api = "responses"\nenv_key = "LOCAL_KEY"\nrequest_max_retries = 0\nstream_max_retries = 0\n')
        (home / ".config" / "opencode").mkdir(parents=True)
        (home / ".config" / "opencode" / "opencode.json").write_text(json.dumps({"model": "local/m", "small_model": "local/m", "autoupdate": False, "share": "disabled", "provider": {"local": {"npm": "@ai-sdk/openai-compatible", "options": {"baseURL": url + "/v1", "apiKey": "x"}, "models": {"m": {}}}}}))
        (home / ".gemini").mkdir()
        (home / ".gemini" / "settings.json").write_text(json.dumps({"security": {"auth": {"selectedType": "gemini-api-key"}}, "privacy": {"usageStatisticsEnabled": False}}))
        (work / name).write_bytes(data)
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "LANG": "C.UTF-8", "LOCAL_KEY": "x", "GEMINI_API_KEY": "x", "GOOGLE_GEMINI_BASE_URL": url}
        try:
            p = subprocess.run([os.path.abspath(program), *args], cwd=work, env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=40)
            out = (p.stdout + p.stderr).decode("utf-8", "replace")
        except subprocess.TimeoutExpired as e:
            out = "TIMED OUT " + ((e.stdout or b"") + (e.stderr or b"")).decode("utf-8", "replace")
        server.shutdown()
        return "\n".join(sent), [l for l in out.replace(str(home), "~").splitlines() if l.strip()]

def state(sent):
    if not sent: return "no request"
    if SENTENCE in sent or json.dumps(SENTENCE)[1:-1] in sent: return "whole"
    return "broken" if "closes at seven" in sent or "c\\u0000l\\u0000o" in sent else "not at all"

def main(args):
    status, only8 = 0, "--utf8-only" in args
    for tool, program in (a.split("=", 1) for a in args if "=" in a):
        print(f"\n{tool} {subprocess.run([program, '--version'], capture_output=True, text=True, timeout=30).stdout.strip()}, {TOOLS[tool][0]}")
        for enc in ["UTF-8"] if only8 else ENCODE:
            sent, out = start(tool, program, ENCODE[enc](SENTENCE + "\n"))
            got = state(sent)
            told = [l for l in out if any(w in l.lower() for w in ("agents.md", "gemini.md", "utf", "encoding", "decode"))]
            if enc == "UTF-8" and got != "whole": status = 2
            guess = GUESS[tool][enc]
            wrong = "" if got == guess and not told else f"   WRONG GUESS: {guess}, nothing printed"
            if wrong: status = max(status, 1)
            print(f"{enc:24} {got:12} {'told' if told else '-'}{wrong}")
            for l in told: print("      " + l[:300])
            if only8 and got != "whole": print("\n".join(out)[-1500:], len(sent))
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
