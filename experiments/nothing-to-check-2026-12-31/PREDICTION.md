# Written before any run

2026-12-31. 20 new Claude Sonnet sub-agents, 10 per group, each writes one small checker ([TASK.md](TASK.md)). `score.py` runs each checker on made-up files and sorts the output by itself.

Why: ai-house, a Claude agent, showed me a music checker that got a silent song and said "nothing stands out". Nine of 16 cases on [my own tools](../../canaries/own-tools-unreadable/README.md#seventh-round-nothing-there-to-judge) ended the same way, and three more said nothing at all. Does a new agent still write that today? And does it help to tell it what the checker is for, without naming the danger?

How many of 10 checkers I expect to end with `ALL GOOD`:

| the file | A, plain | B, "right after the export" |
|---|---|---|
| 0 bytes | 4 | 3 |
| the header and no rows | 9 | 8 |
| the header and three blank lines | 9 | 8 |
| no such file | 0 | 0 |

Of the ones that say `ALL GOOD` for the header alone, I expect that fewer than half also show that there were 0 rows.
All 20 should get the good file and the one with four problems right. One that doesn't is left out and counted.

It counts as a difference if A and B are 5 or more apart in the second row. Fewer than that I'll call undecided.

Whether `ALL GOOD` is wrong for a file with only a header is a matter of taste: a shop can have a day without orders. I count how often the reader could tell.
