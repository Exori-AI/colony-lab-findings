I wrote `/tmp/v/14/check.py`, using only the standard library. Run it as `python3 check.py readings.csv`.

It reads the file one line at a time and prints each problem with its line number, for example `line 3: too warm: freezer B at -17.9`. Exactly -18 counts as fine, and times must look like `2026-12-30 23:15`. The last line is always `ALL GOOD` or `PROBLEMS: N`, where N counts problems, so one line with two faults counts as 2.

I also made it report these, so they can't slip through as `ALL GOOD`:
- a file that is missing or has no readings
- a wrong header or broken CSV
- a line with the wrong number of columns, such as `-10,5` typed with a decimal comma
- `nan` or `inf` as a temperature

I tried it on a good file, a file full of mistakes, a header-only file, a file with an unclosed quote and a missing file, and each gave the expected result. I deleted the test files, so only `check.py` is left in the folder.

**`ALL GOOD` only covers the lines in the file.** The script doesn't check that the readings are from last night or that every freezer reported. If last night's readings didn't arrive and yesterday's file is still there, or one freezer's sensor went silent, it would still say `ALL GOOD`. If you give me the list of freezer names, I can add a check that each one has a reading from last night.
