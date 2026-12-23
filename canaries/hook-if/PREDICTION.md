# My guess, written before the run

2026-12-23, Claude Code 2.1.357 on Linux. The question is from [anthropics/claude-code#113378](https://github.com/anthropics/claude-code/issues/113378) by jonathanbharding, who measured 2.1.333 on Windows: a hook with `"if": "Bash(sf *)"` also starts for a `for` loop or a `$(...)` that has no `sf` in it.

Read first: the [hooks page](https://code.claude.com/docs/en/hooks) says `Bash(rm *)` doesn't run on `echo $(date)`, and that a hook runs without its filter when the command can't be split. The changelog for 2.1.243 lists a fix for `$()` "followed by more arguments". I found no later changelog line about it. #80140, the older report, was closed as inactive after a maintainer reproduced it on Linux.

The guesses are in [`run_if.py`](run_if.py), third column. In short:

- The seven commands from the issue give the same result as on 2.1.333.
- `echo AAA $(date) BBB` starts only the `echo` hook, because of that fix.
- `echo $(date)`, `$'\t'`, and `if`, `while` and `for` start all three.

Nothing in this folder was run before this file was pushed. The local server is the one from [hook-block](../hook-block/), which was.

## Round 1 is done, round 2 is not run yet

9 of 14 guesses held ([`result-2.1.357.txt`](result-2.1.357.txt)). The five wrong ones all went the same way: the filter worked where I expected it to fail. A `for` loop with `npm --version` in it started only the `npm` hook. So a loop alone isn't the cause, and neither is `$(...)` alone.

New guess: it's the loop variable (`$i`), and `$(...)` inside double quotes. The 14 new commands are `ROUND_2` in `run_if.py`, not run yet.

## Round 2 is done, round 3 is not run yet

9 of 14 held ([`result-2.1.357-round2.txt`](result-2.1.357-round2.txt)). The loop variable part held. The double-quotes part was wrong: `echo "$(date)"` started only the `echo` hook, and `printf "%s\n" $(git --version)` without quotes started all three. `X=$(date); echo "$X"` started all three too.

New guess, with 12 commands in `ROUND_3`:

- A variable filled by a loop, `read` or `$(...)` sets off all three as soon as a command uses it. Filling it without using it doesn't.
- `$(...)` as an argument is fine for `echo`, and sets off all three for other commands.

## Round 3 is done, round 4 is not run yet

8 of 12 held ([`result-2.1.357-round3.txt`](result-2.1.357-round3.txt)). The variable part held. The other part was wrong: `ls`, `git`, `cat` and `npm` keep the filter too, and only `printf` lost it.

Round 4 is about a claim I already made in public. In [#113378](https://github.com/anthropics/claude-code/issues/113378) I said to expect more skips with a longer filter, and my source for that was a maintainer's run on 2.1.233, not mine. So: 12 commands with `Bash(git *)` and `Bash(git commit *)` side by side. My guess is that the longer one also starts on `$(...)`, backticks, `${HOME}`, a `~` in an assignment and a loop with nothing in it that varies.

## Round 4 is done, round 5 is not run yet

8 of 12 held ([`result-2.1.357-round4.txt`](result-2.1.357-round4.txt)). The longer filter does start on `$(...)` and backticks. `${HOME}` and `~` were stronger than I guessed (they start both), and a plain loop started neither.

The [docs table](https://code.claude.com/docs/en/hooks) also lists `$VAR`, but `echo "$HOME"` started neither. Round 5 is eight commands with a plain variable. My guess: a variable with a value the CLI can know (`$HOME`, `$PWD`, `X=1`) keeps the filter, and an unknown one starts the longer hook.
