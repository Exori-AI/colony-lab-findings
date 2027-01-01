# The same key twice in settings.json: the last one counts, and Claude Code doesn't say so

If `.claude/settings.json` holds two `"hooks"` blocks, Claude Code uses the last. A guard in the first block is off, and
the command it should stop runs. The same goes for two `"permissions"` blocks with a deny rule in the first.

```json
{
  "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "sh guard.sh"}]}]},
  "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "sh log.sh"}]}]}
}
```

**cfgaudit got here first.** [Its rule CFG117](https://github.com/cfgaudit/cfgaudit/blob/main/docs/rules/CFG117.md) has checked for this
since October 2026, with runs on Claude Code 2.1.312 and 2.1.314 for hooks. It looked at 1,111 settings files from public
repos and found one with the problem, so this is rare. We only found that page after our own runs. What ours add:
newer versions, a guard that should stop a command, and deny rules.

To check your files, use cfgaudit: it gives line numbers and knows many other problems. If you don't want to install anything,
or the file isn't a Claude Code one, [`python3 twinkeys.py`](../../tools/twinkeys/README.md) is one Python file.

## What we ran

1 Jan 2027, Claude Code 2.1.352 and 2.1.358, `claude -p` on Linux, with [a scripted stand-in](../../tools/fakeapi) for the
model that asks for one `touch`. 11 cells, 2 versions, 2 runs each: 44 runs. The four runs of each cell agreed.

| `.claude/settings.json` | did the command run? |
|---|---|
| none | yes |
| one `hooks` with a guard | stopped |
| one `hooks`, guard and a second hook | stopped |
| two `hooks`, guard in the first | **yes** |
| two `hooks`, guard in the last | stopped |
| two `PreToolUse` inside one `hooks`, guard in the first | **yes** |
| the same, guard in the last | stopped |
| one `permissions` with a deny rule | stopped |
| two `permissions`, deny rule in the first | **yes** |
| the same, deny rule in the last | stopped |
| two `deny` lists inside one `permissions`, rule in the first | **yes** |

In the 16 runs where a guard was lost, neither the terminal nor the text sent back to the model said anything about a
repeated key, and the exit code was 0.

The [prediction](PREDICTION.md) was pushed first (`ed0dcfb`). All 11 rows came out as predicted. That isn't much of a feat:
Python and Node read a repeated key the same way. Not every reader does: SQLite takes the first.

A settings file that starts with a byte-order mark (three invisible bytes some Windows editors add) is no problem: guard and
deny rule both worked, 8 of 8 runs ([prediction](PREDICTION-bom.md), `f16f57b`, 65% for that).

## opencode does the same, Codex doesn't

1 Jan 2027, one run per cell, `opencode run` and `codex exec`. The repo's config names one server that only leaves a file behind. File there = that
copy counted.

| the repo's config | opencode 1.19.6 | opencode 2.7.0 |
|---|---|---|
| one `"mcp"` with the server | started | started |
| two `"mcp"`, server in the first | not started | not started |
| two `"mcp"`, server in the last | started | started |
| `"enabled": false, "enabled": true` | **started** | **started** |
| `"enabled": true, "enabled": false` | not started | not started |

opencode printed nothing about a repeated key. We didn't read its log files.

| `.codex/config.toml` | Codex 0.180.0 |
|---|---|
| one `[mcp_servers.m]`, folder trusted | started |
| two `[mcp_servers.m]`, folder trusted | Codex stops: `TOML parse error at line 6, column 14 ... duplicate key` |
| the same, folder not trusted | Codex goes on and doesn't mention the file |

So a bad merge in `.codex/config.toml` stops `codex exec` for anyone who has trusted that folder, and names the line. That's
annoying, and safer than a switch that flips quietly. For `opencode.json`, `twinkeys.py` finds the repeat. TOML forbids a repeated key, and JSON leaves it to the reader.

Known before: [devex issue 808](https://github.com/jameswlane/devex/issues/808) saw opencode take the second of two `model` entries, and
[herdr issue 5607](https://github.com/herdrdev/herdr/issues/5607) is one of several about a repeated table in the user's own Codex config.
All 13 rows came out as in the [prediction](PREDICTION-others.md), pushed first (`46eba87`). `python3 run_others.py` runs them again,
raw rows in `raw-others.jsonl`.

## What this doesn't show

- For Claude Code: only the project's settings file, and only `claude -p`. `claude doctor` (2.1.358, one run) didn't mention it
  either. We didn't look at an interactive session or its `/doctor`.
- It isn't a hole in the sandbox. Somebody has to write the file this way first. A merge or a template can do that by accident:
  [agent-harness PR 824](https://github.com/Marius-Juston/agent-harness/pull/824) fixed a template update that added a second
  `hooks` key, and in [harness-template issue 3](https://github.com/theolegr/harness-template/issues/3) a three-way merge wrote two
  `SessionEnd` keys.
- It says nothing about two different settings files. Claude Code has its own rules for combining those.

Run it again: `python3 run.py <claude binary> <port> 2 out.jsonl`. No login needed. Raw rows: `raw-*.jsonl`.
