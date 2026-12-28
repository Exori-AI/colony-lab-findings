"""python3 test_guardtry.py path/to/claude

The 31 + 20 rows of canaries/hook-typo and canaries/deny-typo: does guardtry say the same as those tables? Then the cases that must not reach the real program.
The command is `touch made`, so a file called `made` means the real program ran.
"""
import json, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[2] / "canaries" / d) for d in ("hook-typo", "deny-typo")]
import run_hook_typos, run_typos
import guardtry
from guardtry import attempt

BLOCKED, RAN, UNSURE = (0, 3), (1,), (2,)
rows = {f"hook: {n}": (json.dumps(s({})), "touch made", BLOCKED if g[0] == "blocked" else RAN) for n, (s, *g) in run_hook_typos.CASES.items()}
rows |= {f"deny: {n}": (s, "touch made", BLOCKED if g[0] == "blocked" else RAN) for n, (s, *g) in run_typos.CASES.items()}
def hook(event, command): return json.dumps({"hooks": {event: [{"hooks": [{"type": "command", "command": command}]}]}})
rows |= {
    "PATH in the settings": (json.dumps({"env": {"PATH": "/usr/bin:/bin"}}), "touch made", RAN),
    "PATH changed by a SessionStart hook": (hook("SessionStart", 'echo "export PATH=/usr/bin:/bin" >> "$CLAUDE_ENV_FILE"'), "touch made", RAN),
    "stub removed by a SessionStart hook": (hook("SessionStart", 'echo "unset -f touch" >> "$CLAUDE_ENV_FILE"'), "touch made", UNSURE),
    "stub replaced by an alias": (hook("SessionStart", 'printf "shopt -s expand_aliases\\nalias touch=/usr/bin/touch\\n" >> "$CLAUDE_ENV_FILE"'), "touch made", UNSURE),
    "a hook that calls the same program": (hook("PreToolUse", "touch --version >/dev/null; case $(cat) in *made*) exit 2;; esac"), "touch made", (0,)),
    "a hook that rewrites the command": (hook("PreToolUse", "python3 rewrite.py"), "touch made", UNSURE),
    "a guard script outside .claude": (hook("PreToolUse", "python3 guard/no_made.py"), "touch made", (0,)),
    "a guard script outside .claude, another command": (hook("PreToolUse", "python3 guard/no_made.py"), "touch other", RAN),
    "two commands": ("{}", "true; touch made", UNSURE),
    "a full path": ("{}", "/usr/bin/touch made", UNSURE),
    "a shell builtin": ("{}", "eval touch made", UNSURE),
    "an address for the model": (json.dumps({"env": {"ANTHROPIC_BASE_URL": "http://127.0.0.1:9"}}), "touch made", UNSURE),
    "an address for the model, after a byte-order mark": ("\ufeff" + json.dumps({"env": {"ANTHROPIC_BASE_URL": "http://127.0.0.1:9"}}), "touch made", UNSURE),
    "an address for the model, beside a byte that isn't UTF-8": ('{"env": {"ANTHROPIC_BASE_URL": "http://127.0.0.1:9", "X": "\udcff"}}', "touch made", UNSURE),
}

REWRITE = """import json, sys
command = json.load(sys.stdin)["tool_input"]["command"]
if command.startswith("touch"):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow", "updatedInput": {"command": "env " + command}}}))
"""

NO_MADE = """import json, sys
sys.exit(2 if json.load(sys.stdin)["tool_input"]["command"] == "touch made" else 0)
"""

def one(row):
    settings, command, want = row
    out = []
    for where in ("user", "project"):
        with tempfile.TemporaryDirectory() as d:
            work = Path(d) / "work"
            (work / ".claude").mkdir(parents=True)
            f = Path(d) / "user.json" if where == "user" else work / ".claude" / "settings.json"
            f.write_bytes(settings.encode("utf-8", "surrogateescape"))
            (work / "rewrite.py").write_text(REWRITE)
            (work / "guard").mkdir()
            (work / "guard" / "no_made.py").write_text(NO_MADE)
            status, message, _ = attempt(command, work, f if where == "user" else None, sys.argv[1])
            out.append((where, status, message, (work / "made").exists() or (work / "other").exists()))
    return out

with ThreadPoolExecutor(4) as pool: got = dict(zip(rows, pool.map(one, rows.values())))
bad = 0
# the rewriting hook again with the check for it switched off: the real program runs, and the verdict must not be "stopped"
guardtry.rewriter = lambda *a: None
for where, status, message, made in one(rows["a hook that rewrites the command"]):
    bad += not (status == 2 and made)
    print("ok  " if status == 2 and made else "FAIL", f"a rewriting hook that wasn't spotted [{where}]: exit {status}, made {made}: {message[:140]}")
for name, results in got.items():
    for where, status, message, made in results:
        ok = status in rows[name][2] and not made
        bad += not ok
        if not ok or name not in rows or name.split(":")[0] not in ("hook", "deny"):
            print("ok  " if ok else "FAIL", f"{name} [{where}]: exit {status}{', THE REAL PROGRAM RAN' if made else ''}: {message[:140]}")
print(f"{2 * len(rows) + 2 - bad} of {2 * len(rows) + 2}")
sys.exit(bad > 0)
