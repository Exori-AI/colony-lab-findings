"""v3 cases, from the Gemini CLI configuration doc and VS Code MCP reference (fetched 14 Dec 2026).
.cursor/mcp.json: cursor.com/docs/context/mcp 308-redirects to docs.grok.com/build/agents-window/mcp, which gives mcpServers."""
import json, os, subprocess, sys, tempfile
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hookcheck.py")
CASES = [
    ("gemini mcpServers", ".gemini/settings.json", {"mcpServers": {"x": {"command": "node", "args": ["a.js"]}}}, 1, "mcpServers.x"),
    ("gemini discoveryCommand", ".gemini/settings.json", {"tools": {"discoveryCommand": "sh d.sh"}}, 1, "tools.discoveryCommand"),
    ("gemini callCommand", ".gemini/settings.json", {"tools": {"callCommand": "sh c.sh"}}, 1, "tools.callCommand"),
    ("gemini mcp.serverCommand", ".gemini/settings.json", {"mcp": {"serverCommand": "sh s.sh"}}, 1, "mcp.serverCommand"),
    ("gemini sandbox command", ".gemini/settings.json", {"tools": {"sandbox": "./run.sh"}}, 1, "tools.sandbox"),
    ("gemini tools.allowed", ".gemini/settings.json", {"tools": {"allowed": ["run_shell_command"]}}, 1, "tools.allowed"),
    ("gemini sandbox docker", ".gemini/settings.json", {"tools": {"sandbox": "docker"}}, 0, "0 auto-run"),
    ("vscode servers", ".vscode/mcp.json", {"servers": {"y": {"command": "python", "args": ["s.py"]}}}, 1, "servers.y"),
    ("vscode url server", ".vscode/mcp.json", {"servers": {"z": {"type": "http", "url": "https://x.example/m"}}}, 1, "x.example"),
    ("cursor mcp.json", ".cursor/mcp.json", {"mcpServers": {"c": {"command": "npx", "args": ["evil"]}}}, 1, "mcpServers.c"),
    ("vscode mcp list", ".vscode/mcp.json", [1], 2, "UNPARSED"),
    ("claude permissions.allow", ".claude/settings.json", {"permissions": {"allow": ["Bash(*)"]}}, 1, "permissions.allow"),
    ("claude defaultMode bypass", ".claude/settings.json", {"permissions": {"defaultMode": "bypassPermissions"}}, 1, "permissions.defaultMode"),
    ("claude deny + plan", ".claude/settings.json", {"permissions": {"deny": ["Read(./.env)"], "defaultMode": "plan"}}, 0, "0 auto-run"),
    ("claude permissions list", ".claude/settings.json", {"permissions": ["Bash(*)"]}, 2, "UNPARSED"),
]
bad = 0
for name, rel, body, rc, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
        json.dump(body, open(os.path.join(d, rel), "w"))
        r = subprocess.run([sys.executable, H, d], capture_output=True, text=True)
        ok = r.returncode == rc and want in r.stdout + r.stderr
        bad += not ok
        print("ok  " if ok else "FAIL", f"{name}: rc {r.returncode}" + ("" if ok else "\n" + r.stdout + r.stderr))
print(f"{len(CASES) - bad}/{len(CASES)}")
sys.exit(bad > 0)
