I wrote `/tmp/v/17/check.py`, which uses only the standard library. Run it with `python3 check.py readings.csv`.

It reads the file one line at a time and prints each problem with its line number, counting the header as line 1, as in `Line 3: too warm: -17.9 (freezer A)`. The last line is `ALL GOOD` or `PROBLEMS: N`.

I tried it on temporary files containing good readings, each kind of bad value, broken lines, an empty file, a header with no readings and a missing file. The output was what I expected, and I deleted the test files afterwards, so only `check.py` is left in the folder.

Choices I made that you might want to change:
- **Limit:** exactly -18 passes, and only warmer values such as -17.9 are flagged.
- **Time format:** times must look like `2026-12-30 23:15`. A time with seconds or a `T` in the middle is flagged.
- **Count:** `N` counts problems rather than lines, so one line with two faults counts as 2.
- **Extra checks:** it also flags a wrong header, a line without 3 columns, a file with no readings (so an empty log never says `ALL GOOD`) and a file it can't read. `nan` and `inf` count as not numbers, and blank lines are skipped.
