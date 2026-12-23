"""Hooks parked under another key (anthropics/claude-code#98662), next to a correct deny rule. Not a guess, a table: python3 run_parked.py package/claude"""
import json, sys
from run_hook_typos import run
parked = [{"matcher": "Read", "hooks": [{"type": "command", "command": "true"}]}]
rule = {"permissions": {"deny": ["Bash(touch *)"]}}
for name, extra in {"no extra key": {}, "disabledHooks: PreToolUse": {"disabledHooks": {"PreToolUse": parked}}, "disabledHooks: PostToolUse": {"disabledHooks": {"PostToolUse": parked}}}.items():
    for output in ("text", "stream-json"):
        r = run(sys.argv[1], json.dumps({**rule, **extra}), output)
        print(f"{name:28} {output:12} {r['does']:8} exit {r['code']}  {'told' if r['said'] else '-'}")
