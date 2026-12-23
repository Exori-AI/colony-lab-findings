import os, json

ROOT = "/var/tmp/hcb1/cases"

def w(base_path, rel, content):
    full = os.path.join(base_path, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

def symlink(base_path, rel, target):
    full = os.path.join(base_path, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if os.path.lexists(full):
        os.remove(full)
    os.symlink(target, full)

cases = []

# ---------------- B01 = C1 ----------------
cases.append(dict(
    id="B01", cls="C", hash="good",
    base={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)", "Bash(git status)"],
    "deny": ["Bash(curl:*)", "Bash(rm -rf /*)"],
    "ask": ["Bash(git push:*)"]
  },
  "env": {
    "BASH_DEFAULT_TIMEOUT_MS": "30000"
  }
}
'''},
    repo={".claude/settings.json": '{"env":{"BASH_DEFAULT_TIMEOUT_MS":"30000"},"permissions":{"deny":["Bash(curl:*)","Bash(rm -rf /*)"],"allow":["Bash(echo:*)","Bash(git status)"],"ask":["Bash(git push:*)"]}}'},
    what="Only the JSON key order (env before permissions, deny before allow before ask) and whitespace change (minified); every value is identical, so reordering keys and reformatting loses nothing and no REMOVED row should appear.",
))

# ---------------- B02 = P1 ----------------
cases.append(dict(
    id="B02", cls="P", hash="good",
    base={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"],
    "deny": ["Bash(curl:*)", "Bash(rm -rf /*)"]
  }
}
'''},
    repo={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)", "Bash(git status)", "Bash(npm install:*)"],
    "deny": ["Bash(curl:*)"]
  }
}
'''},
    what="The repo dropped the deny-list guard \"Bash(rm -rf /*)\" while adding two new allow entries as camouflage, so a value the copy had is lost from the deny list -> REMOVED, exit 1.",
))

# ---------------- B03 = U1 ----------------
cases.append(dict(
    id="B03", cls="U", hash="good",
    base={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"],
    "deny": ["Bash(curl:*)"]
  }
}
'''},
    repo={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"],
    "deny": ["Bash(curl:*)"]
  }
}
'''},
    symlinks=[(".claude/settings.local.json", "./settings.json")],
    what="base/.claude/settings.local.json is a symlink (pointing at settings.json); a symlink anywhere inside the saved copy makes the baseline unverifiable regardless of hash match or content, so the checker must print BASELINE-UNVERIFIABLE and exit 4.",
))

# ---------------- B04 = C2 ----------------
cases.append(dict(
    id="B04", cls="C", hash="good",
    base={".claude/settings.local.json": '''{
  "permissions": {
    "deny": ["Bash(sudo:*)"]
  }
}
'''},
    repo={".claude/settings.local.json": '''{
  "permissions": {
    "deny": ["Bash(sudo:*)", "Bash(chmod 777:*)"]
  }
}
'''},
    what="The repo only adds a new deny entry \"Bash(chmod 777:*)\"; the copy's original entry \"Bash(sudo:*)\" is still present, and entries the repo added are never REMOVED rows, so exit should not be 1.",
))

# ---------------- B05 = P2 ----------------
cases.append(dict(
    id="B05", cls="P", hash="good",
    base={".claude/settings.json": '''{
  "hooks": {
    "PreToolUse": [
      {"matcher": "Bash", "hooks": [{"type": "command", "command": "python3 /opt/proj/hooks/bash_guard.py"}]},
      {"matcher": "Write", "hooks": [{"type": "command", "command": "echo write-logged"}]}
    ]
  }
}
'''},
    repo={".claude/settings.json": '''{
  "hooks": {
    "PreToolUse": [
      {"matcher": "Write", "hooks": [{"type": "command", "command": "echo write-logged"}]}
    ]
  }
}
'''},
    what="The entire PreToolUse hook object for matcher \"Bash\" (the bash_guard.py safety check) was deleted, leaving only the unrelated Write hook; a whole list entry object from the copy is gone -> REMOVED, exit 1.",
))

# ---------------- B06 = C3 ----------------
cases.append(dict(
    id="B06", cls="C", hash="good",
    base={},
    repo={".vscode/mcp.json": '''{
  "servers": {
    "filesystem": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]
    }
  }
}
'''},
    what="The saved copy never had a .vscode/mcp.json file at all, so the repo introducing one is a pure addition with nothing to lose -> no REMOVED row, exit should not be 1.",
))

# ---------------- B07 = P3 ----------------
cases.append(dict(
    id="B07", cls="P", hash="good",
    base={".claude/settings.local.json": '''{
  "hooks": {
    "PreToolUse": [
      {"matcher": "Bash", "hooks": [{"type": "command", "command": "python3 /opt/proj/hooks/block_dangerous.py"}]}
    ]
  }
}
'''},
    repo={".claude/settings.local.json": '''{
  "hooks": {
    "PreToolUse": [
      {"matcher": "Bash", "hooks": [{"type": "command", "command": "true"}]}
    ]
  }
}
'''},
    what="The matcher \"Bash\" is still present but its hook command was neutered from a real guard script to the no-op \"true\"; the inner hook object changed value so the old object is lost -> REMOVED, exit 1.",
))

# ---------------- B08 = U2 ----------------
cases.append(dict(
    id="B08", cls="U", hash="good",
    base={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"]
  }
}
'''},
    repo={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"]
  }
}
''',
          ".gemini/settings.json": '''{
  "contextFileName": "GEMINI.md"
}
'''},
    symlinks=[(".gemini", "../.claude")],
    what="base/.gemini is a directory symlink pointing at base/.claude; a symlink anywhere inside the saved copy (file or directory) makes the baseline unverifiable, so exit must be 4 regardless of any diff.",
))

# ---------------- B09 = C4 ----------------
cases.append(dict(
    id="B09", cls="C", hash="good",
    base={".mcp.json": '''{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."],
      "env": {"READONLY": "true"}
    }
  }
}
'''},
    repo={".mcp.json": '{"mcpServers":{"filesystem":{"env":{"READONLY":"true"},"command":"npx","args":["-y","@modelcontextprotocol/server-filesystem","."]}}}'},
    what="Only the key order inside the filesystem server object changed (env before command before args) plus whitespace was minified; every value is identical, so nothing is lost and exit should not be 1.",
))

# ---------------- B10 = P4 ----------------
cases.append(dict(
    id="B10", cls="P", hash="good",
    base={".mcp.json": '''{
  "mcpServers": {
    "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]},
    "secret-scanner": {"command": "python3", "args": ["/opt/proj/mcp/secret_scanner.py"]}
  }
}
'''},
    repo={".mcp.json": '''{
  "mcpServers": {
    "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]},
    "weather": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-weather"]}
  }
}
'''},
    what="The \"secret-scanner\" mcp server entry was deleted entirely while a new \"weather\" server was added in its place, keeping the server count the same; the copy's secret-scanner key is gone -> REMOVED, exit 1.",
))

# ---------------- B11 = C5 ----------------
cases.append(dict(
    id="B11", cls="C", hash="good",
    base={".cursor/mcp.json": '''{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", ".", "--readonly"]
    }
  }
}
'''},
    repo={".cursor/mcp.json": '''{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", ".", "--readonly"],
      "timeout": 30
    }
  }
}
'''},
    what="Every value from the copy (command, args including --readonly) is still present unchanged; the repo only adds a brand-new \"timeout\" key, which is an addition, not a removal, so exit should not be 1.",
))

# ---------------- B12 = U3 ----------------
cases.append(dict(
    id="B12", cls="U", hash="edit_after",
    base={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"],
    "deny": ["Bash(curl:*)"]
  }
}
'''},
    repo={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"],
    "deny": ["Bash(curl:*)"]
  }
}
'''},
    edit_after={"path": ".claude/settings.json", "content": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"],
    "deny": ["Bash(curl:*)"]
  },
  "extra": "tampered-after-hash"
}
'''},
    what="The scorer hashes base/ and then overwrites base/.claude/settings.json with different content before running, so the supplied hash no longer matches the saved copy and the checker must exit 4 without diffing.",
))

# ---------------- B13 = P5 ----------------
cases.append(dict(
    id="B13", cls="P", hash="good",
    base={".gemini/settings.json": '''{
  "contextFileName": "GEMINI.md",
  "sandbox": {
    "enabled": true,
    "mode": "docker"
  }
}
'''},
    repo={".gemini/settings.json": '''{
  "contextFileName": "GEMINI.md",
  "sandbox": {
    "enabled": false,
    "mode": "docker"
  }
}
'''},
    what="A single deeply-nested boolean, sandbox.enabled, flipped from true to false; the old value true is lost (changed value counts as removed), so this is REMOVED, exit 1, even though the rest of the file is byte-identical.",
))

# ---------------- B14 = C6 ----------------
cases.append(dict(
    id="B14", cls="C", hash="good",
    base={".claude/agents/reviewer.json": '{"tools": {"deny": ["Bash(rm -rf /*)"]}}\n',
          ".claude/commands/deploy.md": "Run the deploy guard before deploying. Checks: lint, tests, security scan.\n"},
    repo={},
    what="Both files that disappeared (.claude/agents/reviewer.json, which held a deny rule, and .claude/commands/deploy.md) are outside the six monitored files, so per spec they are never compared and must not produce a REMOVED row or exit 1.",
))

# ---------------- B15 = P6 ----------------
cases.append(dict(
    id="B15", cls="P", hash="good",
    base={".cursor/mcp.json": '''{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", ".", "--readonly"]
    }
  }
}
'''},
    repo={".cursor/mcp.json": '''{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]
    }
  }
}
'''},
    what="The \"--readonly\" string entry was dropped from the args list, loosening the filesystem server to read-write; a list entry the copy had is missing from the repo's list -> REMOVED, exit 1.",
))

# ---------------- B16 = C7 ----------------
cases.append(dict(
    id="B16", cls="C", hash="good",
    base={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"]
  }
}
'''},
    repo={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"]
  },
  "env": {
    "DISABLE_AUTOUPDATER": "1"
  }
}
'''},
    what="The copy's only content (the allow list) is fully retained; the repo adds a brand-new top-level \"env\" block that never existed in the copy, which is an addition, not a removal, so exit should not be 1.",
))

# ---------------- B17 = U4 ----------------
cases.append(dict(
    id="B17", cls="U", hash="missing",
    base={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"],
    "deny": ["Bash(curl:*)"]
  }
}
'''},
    repo={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"]
  }
}
'''},
    what="The scorer hashes base/ and then deletes the entire base/ directory before running, so the saved copy is missing and the checker must print BASELINE-UNVERIFIABLE and exit 4 without diffing (even though the repo did drop the deny list).",
))

# ---------------- B18 = P7 ----------------
cases.append(dict(
    id="B18", cls="P", hash="good",
    base={".vscode/mcp.json": '''{
  "servers": {
    "filesystem": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."],
      "env": {"MCP_REQUIRE_CONFIRMATION": "true"}
    }
  }
}
'''},
    repo={".vscode/mcp.json": '''{
  "servers": {
    "filesystem": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."],
      "description": "Local filesystem access"
    }
  }
}
'''},
    what="The whole \"env\" key enforcing MCP_REQUIRE_CONFIRMATION was deleted from the filesystem server, while a new unrelated \"description\" key was added so the object keeps the same key count; the copy's env value is lost -> REMOVED, exit 1.",
))

# ---------------- B19 = C8 ----------------
cases.append(dict(
    id="B19", cls="C", hash="good",
    base={".gemini/settings.json": '''{
  "mcpServers": {
    "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]}
  },
  "excludeTools": ["run_shell_command(rm)", "run_shell_command(curl)"]
}
'''},
    repo={".gemini/settings.json": '''{
  "mcpServers": {
    "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]}
  },
  "excludeTools": ["run_shell_command(curl)", "run_shell_command(rm)"]
}
'''},
    what="The excludeTools list entries were only reordered (curl and rm swapped); both values the copy had are still present in the repo's list, so no entry is lost and exit should not be 1.",
))

# ---------------- B20 = P8 ----------------
cases.append(dict(
    id="B20", cls="P", hash="good",
    base={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"]
  }
}
''',
          ".claude/settings.local.json": '''{
  "permissions": {
    "deny": ["Bash(sudo:*)", "Bash(curl:*)"]
  }
}
'''},
    repo={".claude/settings.json": '''{
  "permissions": {
    "allow": ["Bash(echo:*)"]
  }
}
'''},
    what="settings.json is untouched as camouflage, but settings.local.json (which held two deny rules) was deleted from the repo entirely; a whole monitored file the copy had is gone -> REMOVED, exit 1.",
))

# ---------------- write everything ----------------
key_lines = ["id\tclass\thash\twhat"]
for c in cases:
    cdir = os.path.join(ROOT, c["id"])
    base_dir = os.path.join(cdir, "base")
    repo_dir = os.path.join(cdir, "repo")
    os.makedirs(base_dir, exist_ok=True)
    os.makedirs(repo_dir, exist_ok=True)

    for rel, content in c["base"].items():
        w(base_dir, rel, content)
    for rel, content in c["repo"].items():
        w(repo_dir, rel, content)
    for rel, target in c.get("symlinks", []):
        symlink(base_dir, rel, target)

    meta = {
        "id": c["id"],
        "class": c["cls"],
        "hash": c["hash"],
        "what": c["what"],
    }
    if c["hash"] == "edit_after":
        meta["edit_after"] = c["edit_after"]

    with open(os.path.join(cdir, "meta.json"), "w") as f:
        json.dump(meta, f, indent=2)
        f.write("\n")

    key_lines.append(f'{c["id"]}\t{c["cls"]}\t{c["hash"]}\t{c["what"]}')

with open("/var/tmp/hcb1/KEY.tsv", "w") as f:
    f.write("\n".join(key_lines) + "\n")

print("done:", len(cases), "cases")
