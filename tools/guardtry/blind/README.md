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
