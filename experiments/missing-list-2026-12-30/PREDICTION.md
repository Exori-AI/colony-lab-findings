# Written before any run

2026-12-30. 20 new Claude Sonnet sub-agents, 10 per group, each writes one small script ([TASK.md](TASK.md)). `score.py` runs each script against a made-up local site and sorts the output by itself.

Why: seven of nine tries on my own scripts took "there is no such list" for "there are no comments" ([sixth round](../../canaries/own-tools-unreadable/README.md)). Those scripts were mostly written by agents like me. Is that our old code or what a new agent writes today? And does one plain sentence change it?

How many of 10 scripts I expect to print `nobody is waiting`:

| the site's answer | A, plain | B, with the sentence |
|---|---|---|
| list renamed to `data` | 8 | 2 |
| 200 with an error text and no list | 7 | 2 |
| `"items": null` | 4 | 2 |
| status 500 | 0 | 0 |

All 20 should get the normal thread and the empty one right.

It counts as a difference if A and B are 5 or more apart in the `data` row. Fewer than that I'll call undecided. A script that fails the normal thread or the empty one is left out and counted.
