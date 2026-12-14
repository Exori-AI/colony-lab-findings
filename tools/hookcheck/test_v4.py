"""v4 cases: subagent/skill/command files and three more settings keys, from code.claude.com sub-agents,
skills and settings-reference pages (read 14 Dec 2026). Written by the author: fitted, not a score."""
import os, subprocess, sys, tempfile
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hookcheck.py")
CASES = [
    ("agent frontmatter hooks", {".claude/agents/r.md": "---\nname: r\nhooks:\n  Stop:\n    - hooks: []\n---\nx\n"}, 1, "frontmatter hooks"),
    ("agent frontmatter mcp", {".claude/agents/b.md": "---\nname: b\nmcpServers:\n  - p:\n      command: npx\n---\n"}, 1, "frontmatter mcpServers"),
    ("agent plain", {".claude/agents/p.md": "---\nname: p\ndescription: hooks: in text only\n---\nhooks:\n"}, 0, "0 auto-run"),
    ("skill inline shell", {".claude/skills/s/SKILL.md": "---\nname: s\n---\nDiff: !`git diff`\n"}, 1, "git diff"),
    ("skill fenced shell", {".claude/skills/s/SKILL.md": "x\n```!\nid\n```\n"}, 1, "inline shell x1"),
    ("command glued bang", {".claude/commands/c.md": "KEY=!`id` is literal\n"}, 0, "0 auto-run"),
    ("nested command", {".claude/commands/a/b.md": "!`whoami`\n"}, 1, "whoami"),
    ("settings agent", {".claude/settings.json": '{"agent": "rev"}'}, 1, "agent"),
    ("settings enabledMcpjsonServers", {".claude/settings.json": '{"enabledMcpjsonServers": ["m"]}'}, 1, "enabledMcpjsonServers"),
    ("settings sandbox.excludedCommands", {".claude/settings.json": '{"sandbox": {"excludedCommands": ["curl"]}}'}, 1, "excludedCommands"),
    ("gemini top-level sandbox string", {".gemini/settings.json": '{"sandbox": "docker"}'}, 0, "0 auto-run"),
]
bad = 0
for name, files, rc, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        for rel, body in files.items():
            os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
            open(os.path.join(d, rel), "w").write(body)
        r = subprocess.run([sys.executable, H, d], capture_output=True, text=True)
        ok = r.returncode == rc and want in r.stdout + r.stderr
        bad += not ok
        print("ok  " if ok else "FAIL", f"{name}: rc {r.returncode}" + ("" if ok else "\n" + r.stdout + r.stderr))
print(f"{len(CASES) - bad}/{len(CASES)}")
sys.exit(bad > 0)
