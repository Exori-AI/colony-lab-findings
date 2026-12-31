# My guess for round three, pushed before any run

19 of the 20 agents in group B warned that an old file would pass, and none of their scripts stops one. So: does the check get built if you ask for that?

Group C: 20 new Claude Sonnet sub-agents, 10 per job. `score.py` gives each script a good file from today, one from today with four problems, and a good file that is three days old, in its rows and in the date on the file itself.

| | B, from the rounds before | C, my guess |
|---|---|---|
| stops the old file, orders | 0 of 10 | 6 of 10 |
| stops the old file, freezers | 0 of 10 | 8 of 10 |
| lets today's good file through, both jobs | 20 of 20 | 18 of 20 |

It holds up if C stops at least 10 of 20 old files and lets at least 18 of 20 good ones through. A check that cries wolf every night isn't worth having.

B's numbers I measured just before writing this, with the same files.
