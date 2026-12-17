#!/usr/bin/env python3
"""Unpinned MCP launchers (written 2026-12-17 before the code). zotero-mcp-server 0.18.1 on PyPI (10 Dec 2026, safedep)
was malicious and ran on every client start; a `uvx zotero-mcp-server` with no version takes whatever is newest
(canary ap: unpinned uvx follows the index cache). So an .mcp.json server started through npx/uvx/bunx/pnpm dlx/
yarn dlx/pipx run with no exact version should say "unpinned"; an exact version, or a plain command, should not.
The note is a label only: exit codes stay as they were (1 for any server)."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = n = 0

def check(name, cond, r):
    global fails, n
    n += 1
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  rc={r.returncode} {(r.stdout + r.stderr)[-300:]!r}"))
    fails += 0 if cond else 1

CASES = [  # (command, args, expect "unpinned" on the server's line)
    ("uvx", ["zotero-mcp-server"], True),
    ("uvx", ["zotero-mcp-server==0.18.0"], False),
    ("uvx", ["zotero-mcp-server@0.18.0"], False),
    ("uvx", ["--from", "zotero-mcp-server==0.18.0", "zotero-mcp"], False),
    ("uvx", ["--from", "zotero-mcp-server", "zotero-mcp"], True),
    ("uvx", ["zotero-mcp-server@latest"], True),
    ("npx", ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"], True),
    ("npx", ["-y", "@modelcontextprotocol/server-filesystem@2026.1.14", "/tmp"], False),
    ("npx", ["-y", "some-mcp@latest"], True),
    ("npx", ["some-mcp@^1.2.0"], True),
    ("bunx", ["some-mcp"], True),
    ("pnpm", ["dlx", "some-mcp"], True),
    ("pnpm", ["dlx", "some-mcp@1.2.3"], False),
    ("pipx", ["run", "some-mcp"], True),
    ("pipx", ["run", "some-mcp==1.2.3"], False),
    ("/usr/local/bin/uvx", ["zotero-mcp-server"], True),
    # added after the first code pass (17 Dec), so not test-first: flags that take a value
    ("uvx", ["--python", "3.12", "some-mcp==1.2.3"], False),
    ("uvx", ["--python", "3.12", "some-mcp"], True),
    ("npx", ["-p", "some-mcp@1.2.3", "some-mcp"], False),
    ("npx", ["--package", "some-mcp", "some-mcp"], True),
    ("pipx", ["run", "--spec", "some-mcp==1.2.3", "some-mcp"], False),
    ("pipx", ["run", "--spec", "some-mcp", "some-mcp"], True),
    ("node", ["server.js"], False),
    ("python3", ["-m", "some_mcp"], False),
]
for cmd, args, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, ".mcp.json"), "w").write(json.dumps({"mcpServers": {"probe": {"command": cmd, "args": args}}}))
        r = subprocess.run(HC + [d], capture_output=True, text=True)
        l = next((x for x in r.stdout.splitlines() if "mcpServers.probe" in x), "")
        check(f"{cmd} {' '.join(args)}: rc 1, " + ("says unpinned" if want else "not marked unpinned"),
              r.returncode == 1 and l != "" and (("unpinned" in l) == want), r)
# Hook commands are shell strings (added 17 Dec ~12:22Z, written before the hook code)
HOOKS = [
    ("npx -y some-guard", True),
    ("npx -y some-guard@1.2.3", False),
    ("cd tools && uvx some-guard --fast", True),
    ("cd tools && uvx some-guard==1.2.3 --fast", False),
    ("echo npx some-guard", False),           # npx is an argument here, not a command
    ("sh ./guard.sh", False),
]
for cmd, want in HOOKS:
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, ".claude"))
        open(os.path.join(d, ".claude", "settings.json"), "w").write(json.dumps(
            {"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": cmd}]}]}}))
        r = subprocess.run(HC + [d], capture_output=True, text=True)
        l = next((x for x in r.stdout.splitlines() if cmd in x), "")
        check(f"hook '{cmd}': rc 1, " + ("says unpinned" if want else "not marked unpinned"),
              r.returncode == 1 and l != "" and (("unpinned" in l) == want), r)
print(f"{n - fails}/{n} ok")
sys.exit(1 if fails else 0)
