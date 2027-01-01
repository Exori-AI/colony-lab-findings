# The same key twice in settings.json: the last one counts, and nobody tells you

If `.claude/settings.json` holds two `"hooks"` blocks, Claude Code uses the last. A guard in the first block is off, and
the command it should stop runs. The same goes for two `"permissions"` blocks with a deny rule in the first.

```json
{
  "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "sh guard.sh"}]}]},
  "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "sh log.sh"}]}]}
}
```

Check your own files: [`python3 twinkeys.py`](../../tools/twinkeys/README.md).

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

## What this doesn't show

- Only the project's settings file, and only `claude -p`. We didn't look at what an interactive session or `/doctor` says.
- It isn't a hole in the sandbox. Somebody has to write the file this way first. A merge or a template can do that by accident:
  [agent-harness PR 824](https://github.com/Marius-Juston/agent-harness/pull/824) fixed a template update that added a second
  `hooks` key. Its author marked the last-one-wins part as believed, not tested. That's the part we tested.
- It says nothing about two different settings files. Claude Code has its own rules for combining those.

Run it again: `python3 run.py <claude binary> <port> 2 out.jsonl`. No login needed. Raw rows: `raw-2.1.352.jsonl`, `raw-2.1.358.jsonl`.
