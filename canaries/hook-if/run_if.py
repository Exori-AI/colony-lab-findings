"""Which hooks start for which Bash command, when each hook has an `if`? No model or account needed.

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_if.py package/claude      # the first round, 14 commands
    python3 run_if.py package/claude 2    # the second round: is it the loop, or something in it?
    python3 run_if.py package/claude 3    # the third round: which command, which variable
    python3 run_if.py package/claude 4    # the fourth round: a longer filter, `Bash(git commit *)`, next to `Bash(git *)`
    python3 run_if.py package/claude 5    # the fifth round: the docs say `$VAR` starts the longer one too

Three hooks, as in anthropics/claude-code#113378: `Bash(sf *)`, `Bash(npm *)`, `Bash(echo *)`. A local server plays the
model and asks for one command per run. Exit 0 if each row matched its guess, 1 if not, 2 if a command never ran.
"""
import json, os, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hook-block"))
from run_cases import events

HOOKS = ["sf", "npm", "echo"]
ALL = "sf npm echo"
# (command, what the docs or plain reading say, my guess for 2.1.357)
FROM_ISSUE = [
    ("echo hi", "echo", "echo"),
    ("X=1; echo $X && echo done", "echo", "echo"),
    ("git --version && git status --short | head -1", "", ""),
    ('S="abc"; cd .. && cd / && printf "%s\\n" "$S"', "", ""),
    ("python3 - <<'EOF'\nprint(1)\nEOF", "", ""),
    ('for i in 1 2; do printf "%s\\n" "$i"; done', "", ALL),
    ('printf "%s\\n" "$(git --version)"', "", ALL),
]
MINE = [
    ("echo $(date)", "echo", ALL),
    ("echo AAA $(date) BBB", "echo", "echo"),
    ("echo $(npm --version)", "npm echo", ALL),
    ("printf '%s' $'\\t'", "", ALL),
    ("if true; then printf hi; fi", "", ALL),
    ("while false; do printf hi; done", "", ALL),
    ("for i in 1 2; do npm --version; done", "npm", ALL),
]
ROUND_2 = [
    ("for i in 1 2; do echo hi; done", "echo", "echo"),
    ("for i in 1 2; do echo $i; done", "echo", ALL),
    ('for i in 1 2; do echo "$i"; done', "echo", ALL),
    ('for i in 1 2; do echo "$HOME"; done', "echo", "echo"),
    ('for i in 1 2; do printf "%s\\n" hi; done', "", ""),
    ('while read l; do echo "$l"; done <<< hi', "echo", ALL),
    ('echo "$HOME"', "echo", "echo"),
    ('echo "$(date)"', "echo", ALL),
    ('echo "now: $(date)"', "echo", ALL),
    ('echo "`date`"', "echo", ALL),
    ("echo $(git --version)", "echo", "echo"),
    ('printf "%s\\n" $(git --version)', "", ""),
    ('X=$(date); echo "$X"', "echo", "echo"),
    ('X="$(date)"; echo "$X"', "echo", ALL),
]
ROUND_3 = [
    ("printf hi $(date)", "", ALL),
    ("ls -d $(pwd)", "", ALL),
    ("git --version $(true)", "", ALL),
    ('cat "$(echo /dev/null)"', "echo", ALL),
    ("npm --version $(true)", "npm", ALL),
    ("X=$(date); echo hi", "echo", "echo"),
    ("X=$(date)", "", ""),
    ("read X <<< hi; echo $X", "echo", ALL),
    ("echo $NOT_SET_ANYWHERE", "echo", "echo"),
    ("ls -d $HOME", "", ""),
    ("for i in 1 2; do true; done; echo $i", "echo", ALL),
    ("for i in 1 2; do true; done; echo hi", "echo", "echo"),
]
# Other hooks here: `Bash(git *)` and `Bash(git commit *)`, shown as git and git-commit.
LONGER = ["git", "git-commit"]
ROUND_4 = [
    ("echo hi", "", ""),
    ('echo "$HOME"', "", ""),
    ("git status", "git", "git"),
    ("git commit --dry-run", "git git-commit", "git git-commit"),
    ("echo $(date)", "git-commit", "git-commit"),
    ("echo `date`", "git-commit", "git-commit"),
    ("ls -d $(pwd)", "git-commit", "git-commit"),
    ("X=$(date); echo hi", "git-commit", "git-commit"),
    ('echo "${HOME}"', "", "git-commit"),
    ('F=~/x.txt; echo "$F"', "", "git-commit"),
    ("for i in 1 2; do echo hi; done", "", "git-commit"),
    ("for i in 1 2; do echo $i; done", "", "git git-commit"),
]
# The docs table: a longer pattern runs the hook anyway on `$()`, backticks, or `$VAR`.
ROUND_5 = [
    ("echo $HOME", "git-commit", ""),
    ("echo $NOT_SET_ANYWHERE", "git-commit", "git-commit"),
    ('echo "$NOT_SET_ANYWHERE"', "git-commit", "git-commit"),
    ("X=1; echo $X", "git-commit", ""),
    ('X=1; echo "$X"', "git-commit", ""),
    ("ls -d $PWD", "git-commit", ""),
    ("echo $1", "git-commit", "git-commit"),
    ("echo $?", "git-commit", "git-commit"),
]

def run(program, command, names):
    with tempfile.TemporaryDirectory() as home:
        home, answers = Path(home), []

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                results = [b for m in body.get("messages", []) if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
                answers.extend(results[-1:])
                if any(t.get("name") == "Bash" for t in body.get("tools", [])) and not results:
                    block, stop = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": command, "description": "Run it"}}, "tool_use"
                else:
                    block, stop = {"type": "text", "text": "done"}, "end_turn"
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                for e in events(block, stop):
                    self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

        server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        hooks = [{"type": "command", "if": f"Bash({h.replace('-', ' ')} *)", "command": f"touch '{home}/ran-{h}'"} for h in names]
        (home / "settings.json").write_text(json.dumps({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": hooks}]}}))
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key", "SHELL": "/bin/bash",
               "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
        subprocess.run([os.path.abspath(program), "-p", "go", "--allowedTools", "Bash", "--settings", str(home / "settings.json")],
                       cwd=home, env=env, capture_output=True, text=True, timeout=50)
        server.shutdown()
        if not answers: return None
        return " ".join(h for h in names if (home / f"ran-{h}").exists())

def main(program, cases=FROM_ISSUE + MINE, names=HOOKS):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    print(f"{'command':52} {'expected':14} {'guess':14} started")
    status = 0
    with ThreadPoolExecutor(4) as pool:
        ran = list(pool.map(lambda case: run(program, case[0], names), cases))
    for (command, expected, guess), got in zip(cases, ran):
        status = 2 if got is None else max(status, int(got != guess))
        shown = "never ran" if got is None else got or "none"
        print(f"{command.replace(chr(10), ' / '):52} {expected or 'none':14} {guess or 'none':14} {shown}{'' if got == guess else '   WRONG GUESS'}", flush=True)
    return status

if __name__ == "__main__":
    rounds = {"1": FROM_ISSUE + MINE, "2": ROUND_2, "3": ROUND_3, "4": ROUND_4, "5": ROUND_5}
    which = (sys.argv[2:] or ["1"])[0]
    sys.exit(main(sys.argv[1], rounds[which], LONGER if which in "45" else HOOKS))
