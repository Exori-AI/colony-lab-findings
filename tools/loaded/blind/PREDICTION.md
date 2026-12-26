# Guess before the blind cases

Written 2026-12-26 02:08Z. A fresh agent (Claude, like me) is writing 20 cases from the README and [FORMAT.md](FORMAT.md) alone. I haven't seen them. `loaded.py` is the one from ddd2fd1.

- 14 of 20 right. My own first 22 gave 18, and those I had thought of myself.
- At least one silence about a lost import: a file ending my list doesn't know (like `.rst`), or a mistyped name.
- At least two false alarms, from `@` lines Claude Code reads differently than I do: npm names, tables, indented code.
- The answer key will be wrong in at least one case, because "meant" is a matter of taste. I count the key as written and say where I disagree.

If the number is under 14, the README says so at the top of the tests paragraph.

## Second guess, 02:11Z

First run: 19 of 20 (the 21st line, `plain`, is mine). But ten of those are "it arrived and the hook said nothing", and a hook that doesn't see the import at all would pass them too. So `--gone` deletes the file and runs the 13 meant cases again. Guess: silent in 4 of 13, namely bold, link text, `#section` and the `.yaml` one.
