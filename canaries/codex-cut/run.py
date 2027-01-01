"""How much of a long AGENTS.md reaches the model in Codex, and does Codex say so?

    python3 run.py path/to/codex [path/to/another/codex ...]

No account needed: a local server takes the request, keeps it and answers with an error.
Each instruction file is made of numbered 32-byte lines, so the last number that arrives shows where the cut is.
Exit 0 if every row matched its guess, 1 if not, 2 if the short file didn't arrive whole (then no row means anything).
"""
import os, re, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BUDGET = 32 * 1024
TOLD = re.compile(r"budget|truncat|project_doc_max_bytes|Loaded only|Skipped project", re.I)
# name, bytes in the project's top folder, in sub/ (where Codex starts if it has any), in ~/.codex, setting
CASES = [
    ("short file", 1024, 0, 0, None),
    ("exactly 32 KiB", BUDGET, 0, 0, None),
    ("one line more", BUDGET + 32, 0, 0, None),
    ("40,000 bytes", 40000, 0, 0, None),
    ("40,000 bytes, limit set to 65536", 40000, 0, 0, 65536),
    ("32 KiB on top, 1 KiB in the subfolder", BUDGET, 1024, 0, None),
    ("40,000 bytes in ~/.codex only", 0, 0, 40000, None),
]


def text(tag, size):
    assert size % 32 == 0
    return "".join(f"{tag} line {n:06d} {'x' * 17}"[:31].ljust(31, "x") + "\n" for n in range(1, size // 32 + 1))


def start(program, top, sub, home_file, limit, inside=False):
    with tempfile.TemporaryDirectory(dir="/var/tmp") as home:
        home, sent = Path(home), []

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_GET(self): self.answer()
            def do_POST(self):
                sent.append(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8", "replace"))
                self.answer()
            def answer(self):
                body = b'{"error": {"code": 400, "message": "stop here", "type": "invalid_request_error"}}'
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        work = home / "work"
        for d in (home / ".codex", work / ".git", work / "sub"): d.mkdir(parents=True)
        (home / ".codex" / "config.toml").write_text(
            'model = "gpt-5"\nmodel_provider = "local"\n' + (f"project_doc_max_bytes = {limit}\n" if limit else "") +
            f'[model_providers.local]\nname = "local"\nbase_url = "http://127.0.0.1:{server.server_port}/v1"\n'
            'wire_api = "responses"\nenv_key = "LOCAL_KEY"\nrequest_max_retries = 0\nstream_max_retries = 0\n')
        for path, tag, size in ((work, "top", top), (work / "sub", "sub", sub), (home / ".codex", "own", home_file)):
            if size: (path / "AGENTS.md").write_text(text(tag, size))
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "LANG": "C.UTF-8", "LOCAL_KEY": "x"}
        try:
            p = subprocess.run([os.path.abspath(program), "exec", "--skip-git-repo-check", "go"], cwd=work / "sub" if sub or inside else work,
                               env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
            out = (p.stdout + p.stderr).decode("utf-8", "replace")
        except subprocess.TimeoutExpired:
            out = "TIMED OUT"
        server.shutdown()
        return "\n".join(sent), [l for l in out.replace(str(home), "~").splitlines() if TOLD.search(l)], out


def last(sent, tag):
    return max((int(n) for n in re.findall(rf"{tag} line (\d{{6}}) x", sent)), default=0)


def main(programs):
    status = 0
    for program in programs:
        version = subprocess.run([program, "--version"], capture_output=True, text=True).stdout.split()[-1]
        warns = tuple(map(int, version.split(".")[:3])) >= (0, 168, 0)  # my guess was 0.167.0, see README
        print(f"\nCodex {version}")
        for name, top, sub, own, limit in CASES:
            sent, told, out = start(program, top, sub, own, limit)
            room, rows = limit or BUDGET, []
            guess_cut = False
            for tag, size in (("top", top), ("sub", sub)):
                if size:
                    fits = min(size, room); room -= fits; guess_cut |= fits < size
                    rows.append((tag, size // 32, last(sent, tag), fits // 32))
            if own: rows.append(("own", own // 32, last(sent, "own"), own // 32))
            guess_told = warns and (guess_cut or own > BUDGET)
            ok = all(got == want for _, _, got, want in rows) and bool(told) == guess_told and bool(sent)
            if name == "short file" and not (sent and rows[0][2] == rows[0][1]):
                print("the short file didn't arrive, stopping", out[-800:]); return 2
            status |= not ok
            print(f"  {name:40}" + ", ".join(f"{t} {got} of {size} lines" for t, size, got, _ in rows) +
                  f", {'told' if told else 'nothing printed'}{'' if ok else '   WRONG GUESS'}")
            for l in told: print("      " + l[:420])
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
