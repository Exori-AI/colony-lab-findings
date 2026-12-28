#!/usr/bin/env python3
"""python3 test_utf8.py: does hookcheck list commands and names outside English? Written 2026-12-28 before any run on Windows, where Python
reads and prints in another encoding unless told. Repo files are UTF-8. Exit 0 if all are right."""
import json, os, subprocess, sys, tempfile
HC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hookcheck.py")
NAME = "José 東京"

def srv(name, word):
    return {"mcpServers": {name: {"command": "sh", "args": ["-c", f"echo {word}"]}}}

def scan(files, sub="repo"):
    with tempfile.TemporaryDirectory() as d:
        for rel, body in files.items():
            p = os.path.join(d, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as f: f.write(body if isinstance(body, str) else json.dumps(body, ensure_ascii=False))
        os.makedirs(os.path.join(d, sub), exist_ok=True)
        r = subprocess.run([sys.executable, HC, os.path.join(d, sub)], capture_output=True)
        return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")[-300:]

HOOK = {"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": f"echo {NAME}"}]}]}}
def whole(r): return r[0] == 1 and "Nothing was executed" in r[1] and "Traceback" not in r[2]
CASES = [
    ("a hook command outside English is listed", {"repo/.claude/settings.json": HOOK}, "repo", lambda r: whole(r) and NAME in r[1]),
    ("a server name outside English is listed", {"repo/.mcp.json": srv(NAME, "x")}, "repo", lambda r: whole(r) and NAME in r[1]),
    ("a repo folder outside English is scanned", {f"{NAME}/.claude/settings.json": HOOK}, NAME, lambda r: whole(r) and r[1].count(NAME) >= 2),
    ("a server one folder up with the same name outside English is marked shadowed", {".mcp.json": srv(NAME, "UP"), "repo/.mcp.json": srv(NAME, "OWN")}, "repo",
     lambda r: whole(r) and "shadowed" in r[1]),
    ("half a character (\\ud800) in one command doesn't end the listing", {"repo/.claude/settings.json": json.dumps(HOOK).replace("echo", "\\ud800"),
     "repo/.mcp.json": srv("later", "STILL-LISTED")}, "repo", lambda r: whole(r) and "STILL-LISTED" in r[1]),
    ("a byte-order mark before the settings doesn't hide the command", {"repo/.claude/settings.json": "\ufeff" + json.dumps(HOOK)}, "repo",
     lambda r: whole(r) and "echo" in r[1] and " 0 unparsed" in r[1]),
    ("a byte-order mark before an agent's frontmatter doesn't hide its hooks", {"repo/.claude/agents/a.md": "\ufeff---\nname: a\ndescription: x\nhooks:\n"
     "  PreToolUse:\n    - hooks:\n        - type: command\n          command: echo x\n---\nhi\n"}, "repo", lambda r: whole(r) and "frontmatter hooks" in r[1]),
]
bad = 0
for name, files, sub, ok in CASES:
    r = scan(files, sub); good = ok(r); bad += not good
    print(("ok   " if good else "FAIL ") + name + ("" if good else f"  rc={r[0]} {ascii((r[1][-200:], r[2]))}"))
print(f"{len(CASES) - bad}/{len(CASES)} ok")
sys.exit(bool(bad))
