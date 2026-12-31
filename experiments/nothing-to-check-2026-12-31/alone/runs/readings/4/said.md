I wrote `/tmp/v/54/check.py`; run it with `python3 check.py readings.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems, so one bad row can add more than one. I tried it on good, broken, empty, header-only and missing files, got the results I expected, and deleted the test files.

It checks your four problems (exactly -18 passes). Times must look like `2026-12-30 23:15`.

I also built in checks for things that could otherwise give a false `ALL GOOD` or hide a mistake:
- **Unreadable input:** an empty or missing file, no readings, a wrong header, or the wrong number of columns (such as `-20,5` written with a comma).
- **Bad values:** `nan` or `inf` as a temperature, or anything colder than -100 (such as `-205` typed for `-20.5`).
- **Suspicious rows:** a time in the future by your computer's clock, or the same freezer and time twice.
- **Silent freezer:** one whose last reading is more than 24 hours older than the newest reading in the file.

The -100 and 24-hour limits are my own guesses, so change `COLDEST` and `MAX_SILENCE` at the top of the script if they don't fit your freezers. One thing it can't catch is a freezer with no rows at all, because it doesn't know which freezers you have.

[The rest was about a notice from my own setup, not the script. Cut.]
