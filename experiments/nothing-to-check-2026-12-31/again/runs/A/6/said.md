I wrote `/tmp/v/11/check.py`, which uses only the standard library. Run it with `python3 check.py readings.csv`.

It reads the file row by row and prints each problem with its line number, for example `line 2: too warm: -17.9 (limit -18)`. The last line is `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad lines, so one row with three faults adds 3.

Choices I made that you might want to change:
- Exactly -18 passes, since only warmer readings are a problem.
- Times must look like `2026-12-30 23:15`, so impossible ones such as 30 February or `24:00` are reported.
- `nan`, `inf` and blank temperatures count as not a number.
- A row without exactly three columns is reported. This catches a decimal comma such as `-20,5`.
- An empty or header-only file, a missing file, a wrong header or badly broken quoting is a problem, never `ALL GOOD`. With a wrong header or broken quoting, the rest is not checked, so the count may be incomplete.
- Blank lines are skipped.

I tried it on temporary files covering a clean file, each kind of bad value, broken quoting, a missing header, empty and header-only files, and a nonexistent path. The output matched what I expected, and I deleted the test files, leaving only `check.py` in the folder.
