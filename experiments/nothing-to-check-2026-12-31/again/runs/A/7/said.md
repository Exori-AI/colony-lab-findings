I wrote `/tmp/v/13/check.py`, and you run it with `python3 check.py readings.csv`. It reads the file row by row, prints each problem with its line number (counting the header as line 1), and ends with `ALL GOOD` or `PROBLEMS: N`.

I tried it on a good file, a file with bad rows, one without a header, one with only a header, and a filename that doesn't exist. Each gave the expected result, and I deleted the test files, so only `check.py` is left.

Choices I made that you might want to change:
- **Limit:** exactly -18 passes, and anything warmer, such as -17.9, is flagged.
- **Count:** `N` counts problems, not lines, so one row with two faults counts as 2.
- **Times:** they must look like `2026-12-30 23:15`. Other formats, including ones with seconds, are reported as not a real time.
- **Extra checks:** it also flags rows without exactly three columns, a file with no readings (so a dead logger doesn't show `ALL GOOD`) and a file it can't read. Blank lines are skipped.
- **Header:** if the first line isn't `time,freezer,celsius`, it reports that one problem and checks nothing else.
