# One character wrong in a deny rule

A deny rule in Claude Code's `settings.json` is there to stop a command. If you mistype it, does it still stop the command, and does anything tell you?

I put 18 mistakes in the settings file on 2.1.357 (Linux), one at a time. The rule should have been `Bash(touch *)`, and the command was `touch made` under `claude -p` with Bash allowed. In 16 of the 18 the command ran and the CLI exited 0.

**Eight ran with no warning:**

| what the file had | in an editor that uses the schema |
|---|---|
| `"denied": [...]` instead of `"deny"` | flagged |
| `"Deny": [...]` | flagged |
| `Bash[touch *]` | flagged |
| `"permission": {...}` instead of `"permissions"` | not flagged |
| `"deny"` outside `"permissions"` | not flagged |
| `Bash(Touch *)` | not flagged |
| `Bash('touch *')` | not flagged |
| `Bash(touch)`, a valid rule, but for `touch` with nothing after it | not flagged |

`claude doctor` said nothing about these eight either.

**Eight ran with a warning on stderr:** `bash(touch *)`, `Bsh(touch *)`, `Bash (touch *)`, `Bash(touch *` without the last bracket, `touch *`, a comma after the last item, the rule as text instead of a list, and a correct rule in a file that also has `"sandbox": {"enabled": "true"}`. In that last one the quotes around `true` switch off the whole file, deny rule included. `claude doctor` names all eight.

With `--output-format stream-json` none of these warnings came, on stderr or in the stream. chirag127 reported that for broken files in [anthropics/claude-code#115032](https://github.com/anthropics/claude-code/issues/115032), and Jvc0n repeated it on 2.1.357. The [errors page](https://code.claude.com/docs/en/errors) says the warning for an unknown tool name goes to the debug log there.

**Two still blocked:** `Bash(touch*)` without the space, and a correct rule next to a broken `Bash(ls *`.

**To check your own file:**

1. Try it. Ask Claude Code to run something harmless that the rule should stop, and see that it's refused.
2. Run `claude doctor` after each edit. Read what it prints, because the exit code was 0 in all 20 runs.
3. Put `"$schema": "https://json.schemastore.org/claude-code-settings.json"` at the top, so your editor can underline three of the silent eight.

[My guesses](PREDICTION.md) were public before each run. 18 of 20 held in round 1 ([output](result-2.1.357.txt)) and 20 of 20 for `claude doctor` ([output](result-2.1.357-doctor.txt)). The schema column isn't a run: I compared the rules and keys with the published schema on 2026-12-23, and didn't open an editor.

To rerun it, without an account:

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_typos.py package/claude --raw
    python3 run_typos.py package/claude doctor

In the doctor output I shortened the path of the program. One version, one machine, one run per case and output format, user settings only. An interactive session shows some of these mistakes in a dialog or under the banner, and I didn't test that.
