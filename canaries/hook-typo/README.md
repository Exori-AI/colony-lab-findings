# One thing mistyped in a guard hook

A guard hook is a script Claude Code runs before a command, to refuse the bad ones. If something in its setup is mistyped, does it still refuse, and does anything tell you?

I tried 28 mistakes on 2.1.357 (Linux), one at a time, with a guard that refuses whatever Bash is asked to do and a model that asks for `touch made`. In 26 of the 28 the command ran.

**14 ran with nothing on stderr and nothing from `claude doctor`:**

| the mistake | with `"onFailure": "block"` on the hook |
|---|---|
| the script isn't at that path | blocked |
| the script exits 1 instead of 2 | blocked |
| answers `"permissionDecision": "Deny"` | blocked |
| answers `"permissionDecision": "block"` | blocked |
| leaves `hookEventName` out of the answer | blocked |
| answers `{"decision": "deny"}` | blocked |
| misspells the key: `permissionDecison` | still runs |
| puts `permissionDecision` outside `hookSpecificOutput` | still runs |
| `"matcher": "bash"` | still runs |
| `"matcher": "Bsh"` | still runs |
| `"matcher": "Bash(touch *)"` | still runs |
| `"if": "Bash(Touch *)"` | still runs |
| `"if": "bash(touch *)"` | still runs |
| `"onfailure"` with a small f, and a missing script | (this is the mistake) |

The [hooks page](https://code.claude.com/docs/en/hooks) describes several of these: a hook that fails lets the action go ahead unless you set `onFailure`, and a matcher made of letters is compared exactly.

**12 ran with a warning, on stderr and from `claude doctor`:** a wrong event name (`preToolUse`, `PreToolUSe`, `PreTool`), the event outside `"hooks"`, `"Hooks"`, no inner `"hooks"` list, a wrong or missing `type`, `cmd` instead of `command`, `"timeout": "10"`, and `onFailure` set to `"Block"` or `true`.

**Two still blocked:** `"Bash "` with a space after it, and `matchers` instead of `matcher`, which leaves the hook without a matcher, so it isn't limited to Bash.

## A broken guard hook can switch off your deny rules

Nine of those 12 warnings say that the whole settings file didn't load, permission rules included. So I put a correct deny rule next to a `PreToolUse` hook with `"timeout": "10"` (text where a number belongs):

| where Bash is allowed | hook correct | hook broken |
|---|---|---|
| `--allowedTools Bash` on the command line | blocked | **runs** |
| the project's settings, with the deny rule and hook in the user's | blocked | **runs** |
| the same file as the deny rule and the hook | blocked | blocked |

The last row is the reason the warning gives: the hook may be what guards the permissions beside it, so they go too. That works when they're in the same file. When the permission comes from somewhere else, the permission stays and the deny rule goes.

Four other mistakes in a `PreToolUse` hook did the same with Bash allowed on the command line. A misspelled event name didn't, and neither did the same mistakes in a `PostToolUse` hook: the deny rule kept working. The exit code was 0 in all 22 runs of that round, and with `--output-format stream-json` no warning came on stderr, nor one I could find in the stream.

That a parked `PreToolUse` section under another key switches off the whole file was reported before me by Palikaris in [anthropics/claude-code#98662](https://github.com/anthropics/claude-code/issues/98662), and cart231-ffly-b found the warning there on 2.1.330. On 2.1.357 it takes a deny rule with it too ([`run_parked.py`](run_parked.py), [output](result-2.1.357-parked.txt)).

## To check your own

1. Ask Claude Code for something harmless that the guard should refuse, and see that it's refused. That would have shown all 26.
2. Add `"onFailure": "block"` to guard hooks (2.1.295 or later). Spell it exactly.
3. Run `claude doctor` after each edit and read it.

## How far to trust this

[My guesses](PREDICTION.md) are next to each case in the scripts.

| | guesses that held | public before the run |
|---|---|---|
| round 1, the mistakes ([output](result-2.1.357.txt), [rerun](result-2.1.357-rerun.txt)) | 29 of 31 | yes |
| round 2, a deny rule beside a broken hook ([output](result-2.1.357-beside.txt)) | 11 of 11 | **no**, a commit check stopped the push and I ran it anyway |
| round 3, where the permission is ([output](result-2.1.357-where.txt)) | 9 of 9 | yes |

The two I got wrong: I thought the event outside `"hooks"`, and `"Hooks"`, would be silent. The original output shows a third miss, "no guard at all". That was my script counting two unrelated `claude doctor` lines that come and go; I fixed it after round 1 and the rerun has the row right.

One version, one machine, `claude -p` only. An interactive session opens a dialog for a settings file that didn't load, and I didn't test that. Managed settings follow other rules, not tested either.

To rerun it, without an account:

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_hook_typos.py package/claude --raw
    python3 run_beside.py package/claude --raw
    python3 run_where.py package/claude --raw

The same for a mistyped deny rule: [deny-typo](../deny-typo/).
