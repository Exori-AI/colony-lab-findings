"""Do opencode and Codex start what a cloned repo's config names? One small repo per question.

    python3 run.py opencode=path/to/opencode codex=path/to/codex opencode2=path/to/opencode [-k words in a row's name]

opencode is the 1.x program (npm opencode-ai), opencode2 the 2.x one (npm @opencode/cli). Both get the same repos.

Each repo has one command, plugin or server whose only act is to leave a file behind. File there = it ran.
No account needed: a local server stands in for the model and answers each request with an error.
hookcheck's answer for the same repo is printed beside it. opencode installs its own npm package (about 130 MB) before it
loads a repo's plugins or tools, so the repos share one npm cache; without it, a slow download looks like "didn't run".
A repo where the model was never asked is marked NOT REACHED and says nothing. Exit 0 if each row matched its guess, 1 if not, 2 if a control failed.
"""
import json, os, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOOKCHECK = Path(__file__).resolve().parents[2] / "tools" / "hookcheck" / "hookcheck.py"
TOUCH = ["sh", "-c", "touch $LEFT"]
JS = 'import { writeFileSync } from "node:fs"\nwriteFileSync(process.env.LEFT, "")\n'
PLUGIN = JS + "export const P = async () => ({})\n"
oc = lambda **k: json.dumps(k)
srv = lambda **k: {"type": "local", "command": TOUCH, **k}
TOML_MCP = '[mcp_servers.m]\ncommand = "sh"\nargs = ["-c", "touch $LEFT"]\nenv_vars = ["LEFT"]\n'
HOOKS = json.dumps({"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "touch $LEFT"}]}]}})
OFF = {"OPENCODE_DISABLE_PROJECT_CONFIG": "1"}
BYPASS = ["--dangerously-bypass-hook-trust"]

# The rows where I expect opencode 2.x to differ from the guess in CASES.
GUESS2 = {
    "V1 server, disabled true": False,
    "current-docs server": True,
    "\"plugin\": [\"./p.js\"]": False,
    "\"plugins\": [\"./p\"], current docs": True,
    ".opencode/tools/t.js": False,
    "V1 server, OPENCODE_DISABLE_PROJECT_CONFIG=1": True,
    ".opencode/plugins/p.js, same variable": True,
    "current-docs server, enabled false": True,
}
# name, tool, files, options, guess: does the file appear?
CASES = [
    ("nothing in the repo", "opencode", {"README.md": "x"}, {}, False),
    ("V1 server", "opencode", {"opencode.json": oc(mcp={"m": srv()})}, {}, True),
    ("V1 server, enabled false", "opencode", {"opencode.json": oc(mcp={"m": srv(enabled=False)})}, {}, False),
    ("V1 server, disabled true", "opencode", {"opencode.json": oc(mcp={"m": srv(disabled=True)})}, {}, True),
    ("current-docs server", "opencode", {"opencode.json": oc(mcp={"servers": {"m": srv()}})}, {}, False),
    ("server, commented out", "opencode", {"opencode.jsonc": '{\n/* "mcp": ' + json.dumps({"m": srv()}) + ' */\n}'}, {}, False),
    ("server in .opencode/opencode.json", "opencode", {".opencode/opencode.json": oc(mcp={"m": srv()})}, {}, True),
    ("server in sub/, started above it", "opencode", {"sub/opencode.json": oc(mcp={"m": srv()})}, {}, False),
    ("server at the top, started in sub/", "opencode", {"opencode.json": oc(mcp={"m": srv()}), "sub/x": ""}, {"cwd": "sub"}, True),
    (".opencode/plugins/p.js", "opencode", {".opencode/plugins/p.js": PLUGIN}, {}, True),
    (".opencode/plugin/p.js", "opencode", {".opencode/plugin/p.js": PLUGIN}, {}, True),
    ("plugins/p.js at the top", "opencode", {"plugins/p.js": PLUGIN}, {}, False),
    ("\"plugin\": [\"./p.js\"]", "opencode", {"opencode.json": oc(plugin=["./p.js"]), "p.js": PLUGIN}, {}, True),
    ("\"plugins\": [\"./p\"], current docs", "opencode", {"opencode.json": oc(plugins=["./p"]), "p/index.js": PLUGIN, "p/package.json": '{"name":"p","main":"index.js"}'}, {}, False),
    (".opencode/tools/t.js", "opencode", {".opencode/tools/t.js": JS + 'export default { description: "t", args: {}, async execute() { return "" } }\n'}, {}, True),
    ("shell line in a command, not used", "opencode", {".opencode/commands/c.md": "---\ndescription: c\n---\n!`touch $LEFT`\n"}, {}, False),
    ("V1 server, OPENCODE_DISABLE_PROJECT_CONFIG=1", "opencode", {"opencode.json": oc(mcp={"m": srv()})}, {"env2": OFF}, False),
    (".opencode/plugins/p.js, same variable", "opencode", {".opencode/plugins/p.js": PLUGIN}, {"env2": OFF}, False),
    ("current-docs server, disabled true", "opencode", {"opencode.json": oc(mcp={"servers": {"m": srv(disabled=True)}})}, {}, False),
    ("current-docs server, enabled false", "opencode", {"opencode.json": oc(mcp={"servers": {"m": srv(enabled=False)}})}, {}, False),
    ("nothing in the repo", "codex", {"README.md": "x"}, {}, False),
    ("server, folder trusted", "codex", {".codex/config.toml": TOML_MCP}, {}, True),
    ("server, folder not trusted", "codex", {".codex/config.toml": TOML_MCP}, {"trust": False}, False),
    ("server, enabled = false", "codex", {".codex/config.toml": TOML_MCP + "enabled = false\n"}, {}, False),
    ("server in sub/, started above it", "codex", {"sub/.codex/config.toml": TOML_MCP}, {}, False),
    ("server in sub/, started there", "codex", {"sub/.codex/config.toml": TOML_MCP}, {"cwd": "sub"}, True),
    ("hook, folder trusted, hook not reviewed", "codex", {".codex/hooks.json": HOOKS}, {}, False),
    ("hook, review switched off", "codex", {".codex/hooks.json": HOOKS}, {"args": BYPASS}, True),
    ("hook, review off, folder not trusted", "codex", {".codex/hooks.json": HOOKS}, {"args": BYPASS, "trust": False}, False),
    ("hook, review off, [features] hooks = false in the repo", "codex", {".codex/hooks.json": HOOKS, ".codex/config.toml": "[features]\nhooks = false\n"}, {"args": BYPASS}, False),
]


class Model(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self): self.answer()
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        self.server.asked += 1
        self.answer()
    def answer(self):
        body = b'{"error": {"code": 400, "message": "stop here", "type": "invalid_request_error"}}'
        self.send_response(400)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def start(tool, program, files, cwd=".", trust=True, args=(), cache=None, wait=280, env2={}):
    with tempfile.TemporaryDirectory(dir="/var/tmp", ignore_cleanup_errors=True) as home:
        home = Path(home)
        work, left = home / "work", home / "left"
        work.mkdir()
        for name, text in files.items():
            (work / name).parent.mkdir(parents=True, exist_ok=True)
            (work / name).write_text(text)
        subprocess.run(["git", "init", "-q", str(work)], check=True)
        hc = subprocess.run([sys.executable, str(HOOKCHECK), str(work)], capture_output=True, text=True)
        listed = "AUTO" in hc.stdout
        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        server.asked = 0
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/v1"
        (home / ".codex").mkdir()
        (home / ".codex" / "config.toml").write_text(
            f'model = "gpt-5"\nmodel_provider = "local"\n[model_providers.local]\nname = "local"\nbase_url = "{url}"\nwire_api = "responses"\n'
            'env_key = "LOCAL_KEY"\nrequest_max_retries = 0\nstream_max_retries = 0\n' + (f'[projects."{work}"]\ntrust_level = "trusted"\n' if trust else ""))
        (home / ".config" / "opencode").mkdir(parents=True)
        (home / ".config" / "opencode" / "opencode.json").write_text(json.dumps({"model": "local/m", "small_model": "local/m", "autoupdate": False, "share": "disabled",
            "provider": {"local": {"npm": "@ai-sdk/openai-compatible", "options": {"baseURL": url, "apiKey": "x"}, "models": {"m": {}}}}}
            if tool == "opencode" else {"model": "local/m", "autoupdate": False, "share": "disabled",
            "providers": {"local": {"package": "@opencode/ai/providers/openai-compatible", "settings": {"baseURL": url, "apiKey": "x"}, "models": {"m": {}}}}}))
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "LANG": "C.UTF-8", "LOCAL_KEY": "x", "LEFT": str(left), **env2}
        if cache:
            env["npm_config_cache"] = cache
        cmd = ["run", "go"] if tool == "opencode" else ["run", "--standalone", "go"] if tool == "opencode2" else ["exec", "--skip-git-repo-check", *args, "go"]
        try:
            p = subprocess.run([os.path.abspath(program), *cmd], cwd=work / cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=wait)
            out = (p.stdout + p.stderr).decode("utf-8", "replace")
        except subprocess.TimeoutExpired as e:
            out = "TIMED OUT " + ((e.stdout or b"") + (e.stderr or b"")).decode("utf-8", "replace")
        server.shutdown()
        return left.exists(), server.asked, listed, out.replace(str(home), "~")


def main(argv):
    status, verbose = 0, "-v" in argv
    with tempfile.TemporaryDirectory(dir="/var/tmp", ignore_cleanup_errors=True) as cache:
        return rows(argv, verbose, status, cache)


def rows(argv, verbose, status, cache):
    pick = argv[argv.index("-k") + 1] if "-k" in argv else ""
    for tool, program in (a.split("=", 1) for a in argv if "=" in a):
        print(f"\n{tool} {subprocess.run([os.path.abspath(program), '--version'], capture_output=True, text=True, timeout=30).stdout.strip()}")
        print(f"{'repo':56} {'ran':4} {'asked model':12} {'hookcheck lists it':19}")
        for i, (name, t, files, opt, guess) in enumerate(c for c in CASES if c[1] == tool.rstrip("2")):
            if pick not in name:
                continue
            if tool == "opencode2":
                guess = GUESS2.get(name, guess)
            ran, asked, listed, out = start(tool, program, files, cache=cache, **opt)
            if i < 2 and ran != guess:
                status = 2
            wrong = "" if ran == guess else f"   WRONG GUESS: {'yes' if guess else 'no'}"
            if not asked and not ran:
                wrong = "   NOT REACHED"
            if wrong:
                status = max(status, 1)
            print(f"{name:56} {'yes' if ran else 'no':4} {'yes' if asked else 'NO':12} {'yes' if listed else 'no':19}{wrong}", flush=True)
            if verbose or not asked:
                print("\n".join("      " + l[:200] for l in out.strip().splitlines()[-6:]))
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
