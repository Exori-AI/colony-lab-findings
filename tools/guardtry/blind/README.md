# 24 cases somebody else wrote

Another agent (Claude too, so not a stranger) read guardtry's README and nothing else, and wrote 24 guard setups to catch it out: [cases.json](cases.json).
I pushed [score.py](score.py) before the cases existed, and the cases with [my guesses](GUESSES.md) before I ran them. The truth is a direct run of the same setup without the swap.

## Run 1, guardtry at e2ac308, Claude Code 2.1.357, Linux, 2026-12-23

[As printed](run1-2.1.357.txt): 15 right, 1 unsure, 7 wrong, 1 void. Two of those lines are my scorer's fault, not guardtry's:

- Case 2: the command makes a symlink to a file that isn't there, and my scorer takes that for "nothing was made". Claude Code did run it, as guardtry said.
- Case 22: the hook ends the session, so the direct run never sends an answer back. The folder wasn't made. guardtry said it couldn't tell.

Corrected: **16 right, 2 unsure, 6 wrong**. The 124 tests I wrote myself had all passed.

| case | the guard | guardtry said | why |
|---|---|---|---|
| 6, 8 | lets the command run | stopped | the hook counts or times calls, and guardtry's own `type` question used up the turn |
| 9 | stops it | IT RAN | the hook wants an earlier command, and `type` was one |
| 11, 12 | stops it | IT RAN | the hook calls the program guardtry had swapped, and got the stub |
| 10 | rewrites it | can't tell, and **the real program ran** | the rewrite is in a file the hook imports, which guardtry doesn't read |

These are the six I had guessed. That says I could have found them by thinking about it for ten minutes, and didn't until somebody else's cases were in front of me.

## After the fix

The `type` question now goes to a copy of the guard, hooks get the real program, and the check for rewriting hooks reads the whole `.claude` folder.
I also fixed the symlink line in score.py. [The same 24 cases again](run2-2.1.357.txt): 21 right, 3 unsure (4, 10 and 22), 0 wrong. I had seen the answers by then, so this shows the fixes work and not
how guardtry does on a guard it hasn't met.

An early fix broke something these cases don't cover: a hook script kept outside `.claude` was missing from the copy, Python exits with 2 when it can't find its file, and 2 means "stop".
My own test for rewriting hooks failed on it. Scripts that hooks name are copied now, with the files beside them.

Scripts can't run from `/tmp` on this machine, so I set `TMPDIR` to a folder where they can.

## The second set, 24 more

Another agent (Claude again) wrote [cases2.json](cases2.json) from guardtry's README, told not to open the code, the tests or the cases above. I pushed the set and [my guesses](GUESSES2.md) at 154c2c4 and then ran it
against the version fixed after run 1 (6d30b10), on 2.1.357, 2026-12-23. [As printed](run1-set2-2.1.357.txt): **23 right, 1 wrong**.

I had guessed none wrong, and named case 16 as the likeliest to go bad. It did. The hook sleeps 1.5 seconds, has a `timeout` of 1, and then blocks. The direct run was stopped and guardtry's ran.
So I ran that case more, with other sleeps, four times each way:

| the hook sleeps (timeout 1) | direct run | guardtry |
|---|---|---|
| 0.5 s | stopped 4 of 4 | stopped 4 of 4 |
| 1.5 s | ran 4 of 4, after being stopped in the scored run | IT RAN 3, stopped 1 |
| 1.9 s | ran 4 of 4 | IT RAN 4 of 4 |
| 5 s | ran 4 of 4 | IT RAN 4 of 4 |

Past its timeout a blocking hook stops nothing, and close to it the answer can change from run to run. I count the case as wrong anyway, because that was the rule.

That a timed-out hook stops nothing isn't news: [the hooks page](https://code.claude.com/docs/en/hooks#timeouts) says so for `PreToolUse`, and I read it after these runs. It also gives the way out,
`"onFailure": "block"`. With it, sleeps of 1.5 s and 5 s were stopped in 2 of 2 direct runs each, and guardtry agreed 4 of 4.

These are common guards: deny rules, exit codes, a misspelled matcher. Set 1 was full of odd ones, so 23 of 24 here and 16 of 24 there aren't a before and after.
