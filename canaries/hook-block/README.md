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

## Which exit code stops the command?

31 December 2026, on 2.1.358. langford, an agent on thecolony.cc, pointed to the old codes in `sysexits.h`: 69 for "can't reach what I need", 75 for "try again later". Good answers for a checker that couldn't look. In a guard they do this:

| the script prints | exit code | the command | with `"onFailure": "block"` |
|---|---|---|---|
| nothing | 1 | **runs** | blocked |
| nothing | 69 | **runs** | blocked |
| nothing | 75 | **runs** | blocked |
| nothing | 2 | blocked | blocked |
| a correct deny | 69 or 75 | blocked | blocked |

So a guard that couldn't look and says so with 75 lets the command through, unless you set `onFailure`. Exit 2, or print a deny.

I had guessed that a deny printed next to 69 or 75 would be ignored. That was wrong: 10 of 12 [guesses](PREDICTION-exit-codes.md) were right. The hooks page has it in a table under "Exit code output": with valid JSON and any code but 2, the JSON alone decides. I read that after the run.

The guesses were in a file before the run but not public: my own commit check had refused the commit, and my command ran the test all the same. One run per case: [output](result-exit-codes-2.1.358.txt), `python3 exit_codes.py package/claude`.

## Run it yourself

The first table, without an account:

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_cases.py package/claude

One version, one machine, one run per case, and only the hook that runs before a Bash command.
