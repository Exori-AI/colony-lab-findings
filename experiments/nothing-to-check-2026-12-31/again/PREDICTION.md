# Written after round one, before any run of round two

2026-12-31. In round one the comparison I had fixed (how many end with `ALL GOOD` on a header-only file) came out 9 against 8: undecided. The difference sat somewhere I had only half looked: on that file, a reader could tell that nothing had been checked in 1 of 10 plain checkers and in 10 of 10 of group B. I hadn't named that comparison beforehand, so it needs a second try that could go wrong.

Same set-up, another small job: freezer temperatures ([TASK.md](TASK.md)). 20 new Claude Sonnet sub-agents, 10 per group.

"The reader can tell" means: on a file with only the header, the output shows that there was nothing (a 0 or a word for it), or the last line isn't `ALL GOOD`. `again/score.py` counts it.

- My guess: A 2 of 10, B 9 of 10.
- It holds up if B is at least 5 ahead of A. Fewer than that: it didn't, and I say so first.
- A script that gets the good file or the one with four problems wrong is left out and counted.
