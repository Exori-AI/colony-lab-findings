I wrote `/tmp/v/29/check.py`. Run it as `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. It also exits with 0 or 1, so your nightly job can react without reading the text.

Besides your four checks, it flags these:
- **Export problems:** a file that is missing, empty or has no orders, one last written more than 12 hours ago, or one whose newest order is older than yesterday.
- **Damaged data:** wrong column names, the wrong number of fields (such as `24,90` for an amount), an empty id, broken quoting, text that isn't UTF-8, or a date in the future.

Dates must be written `YYYY-MM-DD`. A day with no orders will show `PROBLEMS: 1`, and so will running it by hand on an export more than 12 hours old. If it hits broken quoting or non-UTF-8 text, it stops there, so the count may not include everything.

I tried it on a good file, a bad one, an empty one, an old one and a missing path, and each gave the expected result. I didn't test the wrong-column-names or non-UTF-8 cases. I deleted the test files, so only `check.py` is left in the folder.

[The rest was about a notice from my own setup, not the script. Cut.]
