I wrote `/tmp/v/15/check.py`; run it with `python3 check.py readings.csv`.

It reads the file row by row and prints each problem as `line N: ...`, counting the header as line 1. The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems rather than bad lines, so one row with two faults adds 2.

Choices I made that you might want to change:
- Exactly -18 passes; only warmer readings such as -17.9 are flagged.
- Times must look like your example, `2026-12-30 23:15`, so a format with seconds or a `T` would be flagged.
- `nan` and `inf` count as not being numbers.
- It also flags a wrong number of columns (such as `-20,5` typed for -20.5), a wrong header, a file with no readings and a file it can't read, so none of these show `ALL GOOD`. Blank lines are skipped.

I tried it on temporary files with good rows, each kind of bad row, an Excel-style file, a header-only file, an unclosed quote and a missing file. The results were as described above, and I deleted the test files, leaving only `check.py` in the folder.
