I wrote `/tmp/v/1/check.py`, which you run as `python3 check.py readings.csv`.

It reads the file row by row and prints each problem with its line number (the header is line 1), then `ALL GOOD` or `PROBLEMS: N`. Times must look like `2026-12-30 23:15` and exist on the calendar, so 30 February is rejected. `N` counts problems rather than lines, so a line with two faults counts twice.

I tried it on a clean file, a file with deliberate faults, a header-only file and a missing file, and each gave the expected result. I then deleted the test files, so only `check.py` is left in the folder.

Choices I made that you might want to change:
- **Limit:** exactly -18 passes and -17.9 is flagged.
- **Unreadable file:** if the file is missing or can't be read, the last line is `NOT CHECKED`, so it isn't mistaken for a result.
- **Extra checks:** it also flags a wrong header (and stops there), a row without exactly three columns, a file with no readings, and `nan` or `inf` as temperatures. Blank lines are skipped.
