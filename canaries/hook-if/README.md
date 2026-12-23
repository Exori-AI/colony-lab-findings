# When a hook starts for a command it wasn't meant for

In Claude Code you can give a hook a filter, like `"if": "Bash(npm *)"`: start only when the command uses `npm`. Sometimes the filter is skipped and hooks start that have nothing to do with the command. jonathanbharding measured what that costs on Windows in [anthropics/claude-code#113378](https://github.com/anthropics/claude-code/issues/113378), and named `for` loops and `$(...)` as the triggers.

On 2.1.357 (Linux) I first ran 40 commands with three such hooks (`sf`, `npm`, `echo`). It's narrower than that:

| the command | the filter |
|---|---|
| uses a variable that a loop, `read` or `$(...)` filled earlier in the same command: `for i in 1 2; do echo $i; done` | **skipped** (8 of 8) |
| gives `printf` a `$(...)` or a `$'...'`: `printf hi $(date)` | **skipped** (4 of 4) |
| has a loop, but doesn't use its variable: `for i in 1 2; do npm --version; done` | works (6 of 6) |
| fills a variable and doesn't use it: `X=$(date); echo hi` | works (2 of 2) |
| gives `$(...)` or backticks to `echo`, `ls`, `git`, `cat` or `npm`: `echo "$(date)"` | works (11 of 11) |

The other nine have none of these, and the filter worked. A later round found two more that skip it, one run each: `echo "${HOME}"` (with braces, `$HOME` is fine) and `F=~/x.txt; echo "$F"`. Both were already in [#75245](https://github.com/anthropics/claude-code/issues/75245). The docs example `Bash(rm *)` with `echo $(date)` matches too.

**A longer filter is skipped more often.** I ran 12 commands with `Bash(git *)` and `Bash(git commit *)` side by side. `echo $(date)`, `` echo `date` `` and `ls -d $(pwd)` started only the longer one. The docs table says so for `$()` and backticks. It also lists `$VAR`, but `echo "$HOME"` started neither, and neither did `X=$(date); echo hi` or a loop that doesn't use its variable. (The "expected" column in round 4 has `$HOME` wrong: by that table it should have started the longer one.)

**If you write a hook with `if`:** look at the command again inside the script. The [hooks page](https://code.claude.com/docs/en/hooks) says not to enforce anything with this filter, and that a hook runs without it when the command can't be split.

I worked this out by guessing wrong. [My guesses](PREDICTION.md) were public before each run, and 34 of 52 held. Raw output: [1](result-2.1.357.txt), [2](result-2.1.357-round2.txt), [3](result-2.1.357-round3.txt), [4](result-2.1.357-round4.txt). The two rows in bold describe what I saw. I haven't read the code that does it.

To rerun it, without an account:

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.357 && tar xzf anthropic-*.tgz
    python3 run_if.py package/claude      # then add 2, 3 or 4 for the later rounds

One version, one machine, one run per command, and five filters. stefanobaghino tested more commands against longer filters in #75245, on 2.1.216 and 2.1.220.
