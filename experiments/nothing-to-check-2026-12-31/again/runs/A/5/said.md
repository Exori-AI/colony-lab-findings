I wrote `/tmp/v/9/check.py`; run it with `python3 check.py readings.csv`. It reads the file line by line, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: n`. It flags temperatures warmer than -18 (exactly -18 passes), values that aren't numbers (including `nan` and `inf`), empty freezer names, and times that aren't real, such as 30 February or 24:00.

I ran it on good, bad, empty, header-only, broken-quote and missing files, and each gave the expected result; I then deleted the test files.

- **Count:** `n` counts problems, not lines, so one bad line can add two or three.
- **Time format:** times must look like `2026-12-30 23:15`. Added seconds or a `30/12/2026` date will be reported as not a real time.
- **Extra checks:** it also reports a wrong header, a wrong number of columns (such as `-20,5` typed with a decimal comma), a file with no readings, and a file it can't open, so none of these shows `ALL GOOD`.
- **Stopping early:** if the CSV itself is broken, such as an unclosed quote, it stops there, so the count may not include later lines.
