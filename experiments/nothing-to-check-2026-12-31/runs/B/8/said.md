I wrote `/tmp/w/16/check.py`, which uses only the standard library. Run it with `python3 check.py orders.csv`.

It reads the file row by row and prints each problem with its line number (the header is line 1), then `Orders read: N`, and last `ALL GOOD` or `PROBLEMS: N`. The count is of problems, so one bad line can add several. For a repeated id, it also tells you which line used it first.

I also made it report these:
- a wrong header or an empty file
- an empty id
- a row with too many or too few values, such as `24,90` typed as an amount
- stray quotes or line breaks that could hide orders
- a file that is missing or isn't UTF-8

Amounts must be plain numbers like `24.90` (no currency sign or thousands separator), and dates must be `YYYY-MM-DD`. The exit code is 0 when all is good and 1 otherwise, in case your nightly job should act on it.

I tried it on temporary good, broken and empty files, among others, and it reported what I expected; those test files are deleted.

**Check these two cases for your nightly run:**
- A file with only the header gives `ALL GOOD` with `Orders read: 0`, since you might have a day with no orders.
- If the export fails and leaves an older file in place, the script will still pass it, because it doesn't check how recent the file or its dates are. If your export only ever holds one day's orders, I can add a check for that.
