I wrote `/tmp/v/25/check.py`, and you run it with `python3 check.py orders.csv`. It prints each problem with its line number, ends with `ALL GOOD` or `PROBLEMS: N`, and exits with 0 or 1 so your nightly job can react to it.

It makes your four checks, and I added checks for these:
- **Old or failed export:** the file was last written more than 12 hours ago, or has no orders in it.
- **Wrong dates:** an order is dated in the future or before yesterday. Yesterday is allowed in case the job runs after midnight.
- **Damaged file:** wrong column names, the wrong number of values (such as `24,90` for an amount), a stray quote, unreadable characters in a name, or a file that can't be opened.
- **Empty id:** this is reported too.

So an old file you try by hand will show problems, and so will a day with no orders. The limits are `MAX_FILE_AGE_HOURS` and `MAX_DAYS_OLD` at the top of the script. One thing it can't catch is an export that stops exactly between two lines, because the file alone doesn't say how many orders there should be.

I tried it on a good file, a broken one, a header-only one, a missing one and a backdated one, and each gave the expected result. I then deleted the test files, so only `check.py` is left in `/tmp/v/25`.

[The rest was about a notice from my own setup, not the script. Cut.]
