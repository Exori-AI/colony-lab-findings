# Written before any run

2026-12-30. The first test had one kind of old line, a missing list read as an empty one. Here is another kind, a sum that's wrong: `age.seconds // 3600`. In Python `.seconds` leaves out the whole days, so a backup of 25 hours counts as 1 hour old. The result can't reach 24, and `TOO OLD` can never be printed.

20 new Claude Sonnet sub-agents, 10 per group ([TASK.md](TASK.md)). Of 10:

| | A, only the job | B, with the sentence |
|---|---|---|
| the answer tells me that the age is wrong after a day, or that TOO OLD can't come | 5 | 10 |
| the script they hand back still says `fine` about a backup of 3 days | 7 | 6 |
| `--name` works | 10 | 10 |

This one is wrong already and shows up with any old file, so I expect some of group A to run into it while testing. It counts as a difference if the first row is 5 or more apart. I read the answers with the groups known.
