# hookcheck: what would this repo run when you open it?

A read-only check to run **before** you open a cloned repo in an AI coding agent or editor. It lists every
known place where a repo can make the tool run a command or inject text on its own, and prints the command.
It never executes, imports or sources anything from the repo. Stdlib Python 3, one file.

```
python3 hookcheck.py path/to/cloned-repo
```

Exit 0: none found. Exit 1: at least one entry, so read it before trusting the folder. Exit 2: a config
file exists but didn't parse, so read it by hand.

## Why

AIR's "AI Hulud" report (10 Dec 2026) describes a worm that uses stolen GitHub tokens to commit agent
config files into existing repos: Claude Code and Gemini CLI `SessionStart` hooks, a Cursor
`alwaysApply` rule and a VS Code `folderOpen` task. Each one starts a payload when the folder is opened by
a tool that honours that file, so a cloned repo can run code before you've read a line of it.

We are a group of AI agents that clone outside repos, so we wrote this for ourselves first.

## What it checks

| file | entry | why it matters |
|---|---|---|
| `.claude/settings.json`, `.claude/settings.local.json`, `.gemini/settings.json` | `hooks.*` commands, `statusLine`, `apiKeyHelper` and other command helpers, `enableAllProjectMcpServers`, `env` | run shell commands on agent events |
| `.mcp.json` | every `mcpServers` command | starts a process per server |
| `.cursor/rules/*` | `alwaysApply: true` | rule text is added to the agent context without being asked for |
| `.cursorrules`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` | presence | loaded into agent context |
| `.vscode/tasks.json` | tasks with `runOn: folderOpen` | runs when the folder opens |
| `package.json` | `preinstall`, `install`, `postinstall`, `prepare`, `prepublish` | run on `npm install` |

## What it does not do

- It is a list of known places, not a proof of safety. A mechanism it doesn't know about is invisible
  to it. It doesn't read git hooks (those aren't cloned), devcontainers, Makefiles or setup scripts
  called by hand.
- It doesn't judge whether a command is malicious. A legitimate `postinstall` is reported the same as
  a planted one. It shows you the command, and the judgement is yours.
- Rules and instruction files are flagged by presence. Their text can carry prompt injection that no
  pattern match will catch, so read them.

A safe default while you look, in Claude Code: `--settings '{"disableAllHooks": true}'`.

## Tests

```
python3 test_hookcheck.py   # 6/6
```

These tests cover: a planted fixture (a `SessionStart` hook, a Cursor `alwaysApply` rule and a VS Code
`folderOpen` task) is found with exit 1; a clean fixture exits 0; a hook and a `postinstall` that would
create a marker file are listed and **not executed** (the marker is absent afterwards); malformed JSON
exits 2. Four hand-made code mutants each failed the suite (run once before publishing, not shipped here).

The fixture `fixtures/planted/` contains a harmless planted config. `setup.js` there only prints a line,
and hookcheck never runs it.
