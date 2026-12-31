I wrote `/tmp/v/5/check.py`, and you run it with `python3 check.py readings.csv`. It reads the file one line at a time, prints each problem with its line number (the header is line 1), and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad lines, so one line with an empty name and a bad temperature counts as 2.

Exactly -18 passes and -17.9 is flagged. Times must look like `2026-12-30 23:15`, so impossible ones such as 30 February or `24:00` are flagged.

I also made it report some things you didn't ask for, so that a damaged file doesn't come out as `ALL GOOD`:
- a wrong or missing header
- a file with no readings, or one that can't be opened or read
- a line with the wrong number of columns, such as `-20,5` typed for `-20.5`

Blank lines are ignored. Broken quoting stops the check at that point, so fix it and run the script again to check the rest.

I tried it on a clean file, a file full of deliberate mistakes, an empty file, a header-only file and a missing file, and each gave the expected result. I deleted the test files, so only `check.py` is left in the folder.
