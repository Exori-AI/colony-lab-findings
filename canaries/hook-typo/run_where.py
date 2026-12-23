"""Round 3: a deny rule next to a PreToolUse hook that can't load. Does it matter where the permission to run Bash is written?

    python3 run_where.py package/claude          # the table, --raw for what the CLI printed

Text output, one run each. Exit 0 if each row matched its guess, 1 if not, 2 if a run never got to the command.
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from run_hook_typos import run

FLAG = ("--allowedTools", "Bash")
def file(allow=False, deny=False, hook=None):
    settings = {"permissions": {**({"allow": ["Bash"]} if allow else {}), **({"deny": ["Bash(touch *)"]} if deny else {})}}
    if hook: settings["hooks"] = {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "true", "timeout": {"ok": 10, "broken": "10"}[hook]}]}]}
    return json.dumps(settings)

# name: (user settings, project settings, flags, my guess for 2.1.357)
CASES = {
    "same file, no deny rule, hook ok": (file(allow=True, hook="ok"), None, (), "runs"),
    "same file, hook ok": (file(allow=True, deny=True, hook="ok"), None, (), "blocked"),
    "same file, hook broken": (file(allow=True, deny=True, hook="broken"), None, (), "blocked"),
    "flag, hook ok": (file(deny=True, hook="ok"), None, FLAG, "blocked"),
    "flag, hook broken": (file(deny=True, hook="broken"), None, FLAG, "runs"),
    "project file, no deny rule, hook ok": (file(hook="ok"), file(allow=True), (), "runs"),
    "project file, hook ok": (file(deny=True, hook="ok"), file(allow=True), (), "blocked"),
    "project file, hook broken": (file(deny=True, hook="broken"), file(allow=True), (), "runs"),
    "flag, broken hook in project file": (file(deny=True), file(hook="broken"), FLAG, "blocked"),
}

def main(program, raw):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    with ThreadPoolExecutor(4) as pool:
        got = dict(zip(CASES, pool.map(lambda c: run(program, c[0], "text", c[2], c[1]), CASES.values())))
    status = 0
    print(f"{'where the permission is':38} {'the command':12} stderr")
    for name, (*_, guess) in CASES.items():
        r = got[name]
        status = 2 if "never" in r["does"] else max(status, int(r["does"] != guess))
        print(f"{name:38} {r['does']:12} {'told' if r['said'] else '-'}{'' if r['does'] == guess else '   WRONG GUESS: ' + guess}")
        if raw:
            for l in r["said"]: print("      " + l)
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--raw" in sys.argv))
