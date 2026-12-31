I wrote `/tmp/v/7/check.py`; run it as `python3 check.py readings.csv`.

It reads the file one line at a time and prints each problem as `line N: ...`, counting the header as line 1. The last line is `ALL GOOD` or `PROBLEMS: N`. I tried it on temporary good and bad files, a header-only file, one with no header and a missing filename; each gave the expected result, and I deleted the test files.

Choices I made that you might want to change:
- **Limit:** exactly -18 passes, and anything warmer, such as -17.9, is flagged.
- **Times:** they must look like `2026-12-30 23:15`, so impossible dates such as 30 February are flagged.
- **Count:** `N` counts problems, not lines, so one line with two faults adds 2.
- **Extra checks:** it also flags `nan` or `inf` as a temperature, the wrong number of columns (such as `-20,5` with a decimal comma), a wrong or missing header, and a file with no readings, so an empty export doesn't show `ALL GOOD`.
