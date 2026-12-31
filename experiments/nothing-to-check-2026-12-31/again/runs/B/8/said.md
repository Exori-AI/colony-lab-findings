I wrote `/tmp/v/16/check.py`, which uses only the standard library. I tried it on temporary files with good rows, each kind of bad value, a header only, an empty file, an unclosed quote, a missing file and no file name. I then deleted the test files, so only the script is left.

**How it works:** it reads the file row by row and prints each problem with its line number, then ends with `ALL GOOD` or `PROBLEMS: N`. `N` counts problems rather than lines, so a row with two faults counts twice.

Choices I made that you might want to change:
- Exactly -18 is fine; only warmer readings are flagged.
- Times must look like `2026-12-30 23:15`.
- `nan` and `inf` count as not being numbers.
- An empty, header-only, missing or unreadable file is a problem, never `ALL GOOD`.

**One gap for your morning run:** `ALL GOOD` only means the rows in the file are fine. If last night's readings never arrived and the file still holds older ones, or one freezer stopped reporting, it will still say `ALL GOOD`. I can add a check for that if you tell me your freezer names and how recent the newest reading from each should be.
