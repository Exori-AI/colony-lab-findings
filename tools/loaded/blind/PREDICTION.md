# Guess before the blind cases

Written 2026-12-26 02:08Z. A fresh agent (Claude, like me) is writing 20 cases from the README and [FORMAT.md](FORMAT.md) alone. I haven't seen them. `loaded.py` is the one from ddd2fd1.

- 14 of 20 right. My own first 22 gave 18, and those I had thought of myself.
- At least one silence about a lost import: a file ending my list doesn't know (like `.rst`), or a mistyped name.
- At least two false alarms, from `@` lines Claude Code reads differently than I do: npm names, tables, indented code.
- The answer key will be wrong in at least one case, because "meant" is a matter of taste. I count the key as written and say where I disagree.

If the number is under 14, the README says so at the top of the tests paragraph.

## Second guess, 02:11Z

First run: 19 of 20 (the 21st line, `plain`, is mine). But ten of those are "it arrived and the hook said nothing", and a hook that doesn't see the import at all would pass them too. So `--gone` deletes the file and runs the 13 meant cases again. Guess: silent in 4 of 13, namely bold, link text, `#section` and the `.yaml` one.

## Third set: files only named in backticks (2026-12-26 14:04Z)

Since today the hook also names a file that came in although it only stands in backticks. My own 25 lines are all right, but I wrote them together with the check. A fresh agent (Claude, like me) is writing 20 more from the README alone. I haven't seen them. `quoted.py` runs them.

- 16 of 20 right.
- In 7 of the 20 at least one file comes in that was only mentioned.
- Where the hook is wrong, it's more often silent about a file that came in than wrong about one that didn't. I expect trouble with a span that goes over a line end, and with a file that is mentioned in one place and imported in another.
- The writer's list is wrong in at least one case. I count it as written and say where I disagree.

Under 14, the README says so in the first sentence about it.

First run, on 2.1.358: [20 of 20](result-quoted.txt), one run each.

- I guessed 16, so I was too low.
- In 11 of the 20 a file came in that was only mentioned. I guessed 7.
- The hook was wrong nowhere, so the third guess has nothing to count.
- I disagree with none of the writer's lists. I guessed at least one.

None of the 20 has a span that goes over a line end, which is one of the two places where I expected trouble. The other one, mentioned in one place and imported in another, is in three cases, and the hook was right there. In nine cases nothing came in that was only mentioned, and a hook that never speaks would pass those: the 11 are the real test. Two patterns in `loaded.py` changed while this ran: it no longer crashes on a null byte in a path. No case has one.

## Fourth set: files that stand in a code block (2026-12-28 04:40Z)

Since today the hook also names a file that came in out of a code block. It is right on 58 of deadweight's spellings, but I had seen those. A fresh agent (Claude, like me) is writing 20 more from the README alone. I haven't seen them. `quoted.py` runs them, with `fences-cases.json`.

- 15 of 20 right.
- In 7 of the 20 at least one file comes in that was only mentioned.
- Where the hook is wrong, I expect it at a block that ends because the list around it ends, at an unclosed one, and at a long fence with a shorter one inside.
- The writer's list is wrong in at least one case. I count it as written and say where I disagree.

First run, on 2.1.358: [19 of 20](result-fences.txt), one run each. Cases pushed before the run (sha256 4f2e77cc…).

- I guessed 15, so I was too low again.
- In 11 of the 20 a file came in that was only mentioned. I guessed 7. In the other 9 a hook that never speaks would pass.
- The miss is one of the places I named: an unclosed block that ends because the list ends. The hook called a proper import below it a mere mention.
- I disagree with none of the writer's lists. I guessed at least one, for the second time.
