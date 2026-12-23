"""Round 2: a correct deny rule, and next to it in the same settings.json a hook with a mistake. Does the deny rule still work?

    python3 run_beside.py package/claude          # the table
    python3 run_beside.py package/claude --raw    # and what the CLI printed

The hook itself never refuses anything (its command is `true`), so if the command is stopped, the rule did it. Text output and
stream-json, one run each. Exit 0 if each row matched its guess, 1 if not, 2 if a run never got to the command.
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from run_hook_typos import run

def beside(event, place="hooks", matcher="Bash", **fields):
    group = [{"matcher": matcher, "hooks": [{"type": "command", "command": "true", **fields}]}]
    settings = {"permissions": {"deny": ["Bash(touch *)"]}}
    return json.dumps({**settings, event: group} if place == "top" else {**settings, "hooks": {event: group}})

# name: (settings.json, my guesses for 2.1.357: the command, told in text output, told in stream-json)
CASES = {
    "PreToolUse, correct": (beside("PreToolUse"), "blocked", "-", "-"),
    'PreToolUse, timeout "10"': (beside("PreToolUse", timeout="10"), "runs", "told", "-"),
    "PreToolUse, type cmd": (beside("PreToolUse", type="cmd"), "runs", "told", "-"),
    "PreToolUse, onFailure Block": (beside("PreToolUse", onFailure="Block"), "runs", "told", "-"),
    'PreToolUse, matcher ["Bash"]': (beside("PreToolUse", matcher=["Bash"]), "runs", "told", "-"),
    "PreToolUse, outside hooks": (beside("PreToolUse", place="top"), "runs", "told", "-"),
    "PreToolUSe": (beside("PreToolUSe"), "blocked", "told", "-"),
    'PostToolUse, timeout "10"': (beside("PostToolUse", timeout="10"), "blocked", "told", "-"),
    "PostToolUse, type cmd": (beside("PostToolUse", type="cmd"), "blocked", "told", "-"),
    'PostToolUse, matcher ["Bash"]': (beside("PostToolUse", matcher=["Bash"]), "blocked", "told", "-"),
    "PostToolUse, outside hooks": (beside("PostToolUse", place="top"), "blocked", "-", "-"),
}

def main(program, raw):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    jobs = [(name, output) for name in CASES for output in ("text", "stream-json")]
    with ThreadPoolExecutor(4) as pool:
        got = dict(zip(jobs, pool.map(lambda j: run(program, CASES[j[0]][0], j[1]), jobs)))
    status = 0
    print(f"{'the hook beside the rule':34} {'the command':12} {'text':6} {'json':6} exit")
    for name, (_, *guess) in CASES.items():
        t, j = got[name, "text"], got[name, "stream-json"]
        does = t["does"] if t["does"] == j["does"] else f"{t['does']}/{j['does']}"
        row = [does, "told" if t["said"] else "-", "told" if j["said"] else "-"]
        status = 2 if "never" in does else max(status, int(row != guess))
        print(f"{name:34} {row[0]:12} {row[1]:6} {row[2]:6} {t['code']}/{j['code']}{'' if row == guess else '   WRONG GUESS: ' + ' '.join(guess)}")
        if raw:
            for o, r in (("text", t), ("stream-json", j)):
                for l in r["said"]: print(f"      {o}: {l}")
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--raw" in sys.argv))
