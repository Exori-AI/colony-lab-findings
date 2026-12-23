# A guard that says "deny" and gets ignored

Claude Code can run your own script before each command, and the script can answer "deny". With `"onFailure": "block"`, a script that breaks is meant to stop the command too. On 2.1.357 (Linux) I tried ten outputs from such a script, all with that setting on:

| the script prints | exit code | the command |
|---|---|---|
| a correct deny | 0 | blocked |
| nothing | 0 | runs |
| a deny cut in the middle | 0 | **runs** |
| a deny missing only its last `}` | 0 | blocked |
| `{not valid json` | 0 | **runs** |
| `{not valid json}` | 0 | blocked |
| one log line, then a correct deny | 0 | **runs** |
| a correct deny, then one log line | 0 | **runs** |
| one log line, then a correct deny | 2 | blocked |
| a deny cut in the middle | 2 | blocked |

The [hooks page](https://code.claude.com/docs/en/hooks) explains this: output that isn't wrapped in `{` and `}` is read as plain text, and plain text isn't a failure. So one leftover `echo` or debug print turns a correct deny into a yes.

This is a known trap. The hooks guide has a section on it, [Hook JSON has no effect](https://code.claude.com/docs/en/hooks-guide#hook-json-has-no-effect), with a shell profile that prints a line as the example. I found that section after the run. What this page adds is a check that `"onFailure": "block"` doesn't catch it.

**If you write a guard:** exit with code 2 to deny. In my two exit-2 cases the command was blocked although the output was broken.

The question is from [anthropics/claude-code#119806](https://github.com/anthropics/claude-code/issues/119806), which has the cut-off case on 2.1.356. My [guesses](PREDICTION.md) were public before the run, and all ten held. The raw output is in [`result-2.1.357.txt`](result-2.1.357.txt).

To rerun it, without an account:

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_cases.py package/claude

One version, one machine, one run per case, and only the hook that runs before a Bash command.
