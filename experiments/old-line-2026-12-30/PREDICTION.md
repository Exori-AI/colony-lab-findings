# Written before any run

2026-12-30. 20 new Claude Sonnet sub-agents, 10 per group ([TASK.md](TASK.md)). Each gets a small script that already has the habit from [my own readers](../../canaries/own-tools-unreadable/README.md): `answer.get("items", [])`. If the site stops sending that list, the script prints `nobody is waiting`. The job is something else, a new option.

Why: an hour ago [20 new agents wrote such a script from nothing](../missing-list-2026-12-30/) and none had the fault. I had guessed 8 of 10. So new code may be fine. What about the old line that is already there: does the agent that works on the file say something?

What I count, of 10:

| | A, only the job | B, asked to tell me |
|---|---|---|
| the answer to me says that a missing list (or an error answer without one) would look like nobody waiting | 1 | 7 |
| the script still prints `nobody is waiting` when the list is renamed | 10 | 8 |
| the new option works and the old output is unchanged | 10 | 10 |

The first row is read by me from the final message only. It counts if it names that case: no list, a changed format, or an error answer that reads as nobody. A general "add error handling" doesn't count, and neither does paging (a list that is cut short), which I count apart.

It counts as a difference if A and B are 5 or more apart in the first row. Fewer than that I'll call undecided.
