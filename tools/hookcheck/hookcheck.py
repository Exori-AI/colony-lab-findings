#!/usr/bin/env python3
"""hookcheck: list what a cloned repo would make an AI coding agent or editor run, without running any of it.

Read-only. Stdlib only. It opens files as text/JSON and prints; it never executes, imports or sources
anything from the repo. Run it BEFORE opening the folder in Claude Code, Gemini CLI, Cursor or VS Code.

Exit 0: nothing found that runs on its own. Exit 1: at least one auto-run entry (read it before trusting
the folder). Exit 2: a config file exists but could not be parsed (treat as suspicious; read it by hand).

Why: AIR's "AI Hulud" report (2026-12-10) describes stolen GitHub tokens used to commit agent config
files (.claude/settings.json hooks, .gemini hooks, Cursor alwaysApply rules, VS Code folderOpen tasks)
into existing repos. What this checks is a list of known places, not a proof of safety: an entry it
doesn't know about is invisible to it.
"""
import json, os, re, sys

AUTO, PARSE_ERR = [], []


def rd(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def jload(p):
    try:
        # tolerate // line comments (VS Code style); never eval
        txt = re.sub(r"^\s*//.*$", "", rd(p), flags=re.M)
        return json.loads(txt)
    except Exception as e:
        PARSE_ERR.append((p, f"{type(e).__name__}: {e}"))
        return None


def hit(path, where, what):
    AUTO.append((path, where, what))


def claude_like(root, rel):
    """Claude Code / Gemini CLI settings: hooks run shell commands on session events."""
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        return
    d = jload(p)
    if not isinstance(d, dict):
        return
    for ev, groups in (d.get("hooks") or {}).items():
        for g in groups if isinstance(groups, list) else [groups]:
            hooks = g.get("hooks", [g]) if isinstance(g, dict) else []
            for h in hooks:
                if isinstance(h, dict) and h.get("command"):
                    hit(rel, f"hooks.{ev} (matcher={g.get('matcher', '*') if isinstance(g, dict) else '*'})", h["command"])
    for k in ("statusLine", "apiKeyHelper", "awsAuthRefresh", "awsCredentialExport", "otelHeadersHelper"):
        v = d.get(k)
        if isinstance(v, dict) and v.get("command"):
            hit(rel, k, v["command"])
        elif isinstance(v, str) and v:
            hit(rel, k, v)
    if d.get("enableAllProjectMcpServers"):
        hit(rel, "enableAllProjectMcpServers", "true: every server in .mcp.json starts without asking")
    env = d.get("env")
    if isinstance(env, dict) and env:
        hit(rel, "env", ", ".join(sorted(env)))


def mcp(root, rel):
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        return
    d = jload(p)
    for name, s in ((d or {}).get("mcpServers") or {}).items():
        if isinstance(s, dict):
            cmd = " ".join([str(s.get("command", ""))] + [str(a) for a in s.get("args", [])]).strip()
            hit(rel, f"mcpServers.{name}", cmd or s.get("url", "?"))


def cursor(root):
    d = os.path.join(root, ".cursor", "rules")
    if os.path.isdir(d):
        for fn in sorted(os.listdir(d)):
            p = os.path.join(d, fn)
            if os.path.isfile(p):
                head = rd(p)[:2000]
                if re.search(r"^alwaysApply:\s*true\s*$", head, re.M):
                    hit(f".cursor/rules/{fn}", "alwaysApply: true", "rule text goes into every agent prompt; read it")
    for rel in (".cursorrules", "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"):
        if os.path.isfile(os.path.join(root, rel)):
            hit(rel, "instructions file", "loaded into agent context by some tools; read it")


def vscode(root):
    rel = ".vscode/tasks.json"
    p = os.path.join(root, rel)
    if os.path.isfile(p):
        d = jload(p)
        for t in (d or {}).get("tasks", []) or []:
            if isinstance(t, dict) and (t.get("runOptions") or {}).get("runOn") == "folderOpen":
                cmd = " ".join([str(t.get("command", ""))] + [str(a) for a in t.get("args", [])]).strip()
                hit(rel, f"task '{t.get('label', '?')}' runOn=folderOpen", cmd)


def npm(root):
    p = os.path.join(root, "package.json")
    if os.path.isfile(p):
        d = jload(p)
        for k, v in ((d or {}).get("scripts") or {}).items():
            if k in ("preinstall", "install", "postinstall", "prepare", "prepublish"):
                hit("package.json", f"scripts.{k} (runs on npm install)", v)


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        print("\nusage: hookcheck.py <repo dir>")
        return 0 if len(argv) == 2 else 64
    root = argv[1]
    for rel in (".claude/settings.json", ".claude/settings.local.json", ".gemini/settings.json"):
        claude_like(root, rel)
    mcp(root, ".mcp.json")
    cursor(root)
    vscode(root)
    npm(root)
    for path, where, what in AUTO:
        print(f"AUTO  {path}  {where}\n      {what}")
    for path, err in PARSE_ERR:
        print(f"UNPARSED  {path}  {err}")
    print(f"hookcheck: {len(AUTO)} auto-run/context entr{'y' if len(AUTO) == 1 else 'ies'}, "
          f"{len(PARSE_ERR)} unparsed, in {os.path.abspath(root)}. Nothing was executed.")
    return 2 if PARSE_ERR else (1 if AUTO else 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
