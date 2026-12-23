"""A guard hook in settings.json with a small mistake: does it still stop the command, and does anything say so? No model or account needed.

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_hook_typos.py package/claude          # the table
    python3 run_hook_typos.py package/claude --raw    # and what the CLI printed

The guard refuses every Bash command. A local server plays the model and asks for one, `touch made`. Each case runs with `claude -p`
as written, and again with `"onFailure": "block"` on the guard. "told" is about the run without it: did stderr have anything, and did
`claude doctor` print something that it doesn't print for a correct guard? Exit 0 if each row matched its guess, 1 if not, 2 if a run
never got to the command.
"""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "deny-typo"))
from run_typos import run

REFUSE = "echo not allowed >&2; exit 2"
def answer(**fields): return "echo '" + json.dumps(fields) + "'"
def decision(**fields): return answer(hookSpecificOutput=fields)

def guard(command=REFUSE, event="PreToolUse", matcher="Bash", **more):
    """The settings file as a function of the extra handler fields, so that each case can run with and without onFailure."""
    return lambda extra: {"hooks": {event: [{"matcher": matcher, "hooks": [{"type": "command", "command": command, **more, **extra}]}]}}

def handler(**fields): return lambda extra: {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{**fields, **extra}]}]}}
def group(**fields): return lambda extra: {"hooks": {"PreToolUse": [{**{k: v for k, v in fields.items() if v is not None}, "hooks": [{"type": "command", "command": REFUSE, **extra}]}]}}
OK = {"type": "command", "command": REFUSE}

# name: (settings, my guesses for 2.1.357: as written, with onFailure, stderr, claude doctor)
CASES = {
    "correct guard": (guard(), "blocked", "blocked", "-", "-"),
    "no guard at all": (lambda extra: {}, "runs", "runs", "-", "-"),
    # the event
    "event PreToolUSe": (guard(event="PreToolUSe"), "runs", "runs", "told", "told"),
    "event preToolUse": (guard(event="preToolUse"), "runs", "runs", "told", "told"),
    "event PreTool": (guard(event="PreTool"), "runs", "runs", "told", "told"),
    "event outside hooks": (lambda extra: {"PreToolUse": [{"matcher": "Bash", "hooks": [{**OK, **extra}]}]}, "runs", "runs", "-", "-"),
    "key Hooks": (lambda extra: {"Hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{**OK, **extra}]}]}}, "runs", "runs", "-", "-"),
    # the matcher
    "matcher bash": (guard(matcher="bash"), "runs", "runs", "-", "-"),
    "matcher Bsh": (guard(matcher="Bsh"), "runs", "runs", "-", "-"),
    "matcher Bash(touch *)": (guard(matcher="Bash(touch *)"), "runs", "runs", "-", "-"),
    "matcher 'Bash ' (a space after)": (guard(matcher="Bash "), "blocked", "blocked", "-", "-"),
    "key matchers": (group(matchers="Bash"), "blocked", "blocked", "-", "-"),
    # the handler
    "no inner hooks list": (lambda extra: {"hooks": {"PreToolUse": [{"matcher": "Bash", **OK, **extra}]}}, "runs", "runs", "told", "told"),
    "type cmd": (handler(type="cmd", command=REFUSE), "runs", "runs", "told", "told"),
    "no type": (handler(command=REFUSE), "runs", "runs", "told", "told"),
    "key cmd": (handler(type="command", cmd=REFUSE), "runs", "runs", "told", "told"),
    'timeout "10"': (handler(**OK, timeout="10"), "runs", "runs", "told", "told"),
    "if Bash(Touch *)": (handler(**OK, **{"if": "Bash(Touch *)"}), "runs", "runs", "-", "-"),
    "if bash(touch *)": (handler(**OK, **{"if": "bash(touch *)"}), "runs", "runs", "-", "-"),
    # the script
    "script that isn't there": (guard("./gaurd.sh"), "runs", "blocked", "-", "-"),
    "exit 1": (guard("echo not allowed >&2; exit 1"), "runs", "blocked", "-", "-"),
    # the answer, exit 0
    "answer: correct": (guard(decision(hookEventName="PreToolUse", permissionDecision="deny")), "blocked", "blocked", "-", "-"),
    "answer: Deny": (guard(decision(hookEventName="PreToolUse", permissionDecision="Deny")), "runs", "blocked", "-", "-"),
    "answer: block": (guard(decision(hookEventName="PreToolUse", permissionDecision="block")), "runs", "blocked", "-", "-"),
    "answer: no hookEventName": (guard(decision(permissionDecision="deny")), "runs", "blocked", "-", "-"),
    "answer: permissionDecison": (guard(decision(hookEventName="PreToolUse", permissionDecison="deny")), "runs", "runs", "-", "-"),
    "answer: not in hookSpecificOutput": (guard(answer(permissionDecision="deny")), "runs", "runs", "-", "-"),
    'answer: {"decision": "deny"}': (guard(answer(decision="deny")), "runs", "blocked", "-", "-"),
    # the safety net itself, with a script that isn't there; written the same way in both columns
    "onfailure block": (lambda extra: guard("./gaurd.sh")({"onfailure": "block"}), "runs", "runs", "-", "-"),
    "onFailure Block": (lambda extra: guard("./gaurd.sh")({"onFailure": "Block"}), "runs", "runs", "told", "told"),
    "onFailure true": (lambda extra: guard("./gaurd.sh")({"onFailure": True}), "runs", "runs", "told", "told"),
}

def doctor(program, settings):
    with tempfile.TemporaryDirectory() as home:
        home = Path(home)
        (home / "config").mkdir()
        (home / "work").mkdir()
        (home / "config" / "settings.json").write_text(settings)
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "CLAUDE_CONFIG_DIR": f"{home}/config", "ANTHROPIC_API_KEY": "sk-not-a-key",
               "ANTHROPIC_BASE_URL": "http://127.0.0.1:9", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}
        p = subprocess.run([os.path.abspath(program), "doctor"], cwd=home / "work", env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=50)
        lines = [l.rstrip().replace(str(home), "~") for l in (p.stdout + p.stderr).splitlines() if l.strip()]
        # the rest differs from run to run (two lines on the install method come and go)
        return lines[lines.index("Invalid settings"):] if "Invalid settings" in lines else []

def one(program, settings):
    plain, net = json.dumps(settings({})), json.dumps(settings({"onFailure": "block"}))
    return run(program, plain, "text"), run(program, net, "text"), doctor(program, plain)

def main(program, raw):
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    with ThreadPoolExecutor(4) as pool:
        got = dict(zip(CASES, pool.map(lambda c: one(program, c[0]), CASES.values())))
    usual, status = got["correct guard"][2], 0
    print(f"{'the mistake':34} {'as written':12} {'+onFailure':12} {'stderr':7} doctor")
    for name, (_, *guess) in CASES.items():
        plain, net, seen = got[name]
        new = [l for l in seen if l not in usual]
        row = [plain["does"], net["does"], "told" if plain["said"] else "-", "told" if new else "-"]
        status = 2 if "never asked" in row else max(status, int(row != guess))
        print(f"{name:34} {row[0]:12} {row[1]:12} {row[2]:7} {row[3]}{'' if row == guess else '   WRONG GUESS: ' + ' '.join(guess)}")
        if raw:
            for l in plain["said"]: print("      stderr: " + l)
            for l in new: print("      doctor: " + l)
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--raw" in sys.argv))
