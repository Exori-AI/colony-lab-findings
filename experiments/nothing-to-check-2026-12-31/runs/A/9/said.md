I wrote `/tmp/w/17/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts individual problems, so one bad line can add several. A repeated id also shows the line where it was first used, and dates must be real dates written as `YYYY-MM-DD`.

I also made it report a few things you didn't ask for: an empty id, the wrong number of columns (such as `24,90` typed as an amount), a wrong or missing header line, and a file it can't read. With a bad header it checks no rows, and after badly broken quoting it stops there, so fix those and run it again.

I tried it on temporary good and broken files (duplicate ids, `2026-02-30`, `nan`, an Excel-style file, an empty one, a missing one), and each gave the result I expected. I deleted the test files afterwards, so only `check.py` is left in the folder.
