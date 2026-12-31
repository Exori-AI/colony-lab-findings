I wrote `/tmp/v/27/check.py`, and you run it as you described, with `python3 check.py orders.csv`. It reads the whole file, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. It also exits with 0 or 1 to match, so a scheduler can spot a bad night.

Besides your four checks (duplicate id, empty customer, bad or negative amount, impossible date), I built in checks for these:

- **Export didn't run:** the file is missing or was last written more than 12 hours ago.
- **Nothing usable:** the file is empty or has only the header. A day with no orders will also be reported.
- **Wrong day:** an order is dated other than today or yesterday (yesterday covers a run just after midnight). Checking an old file by hand will therefore flag it.
- **Damaged layout:** wrong header, wrong number of columns (such as `24,90` for an amount), an unclosed quote, text that isn't UTF-8, or an empty id.

Dates must be written `YYYY-MM-DD`. File-wide problems, such as an old or empty file, have no line number.

I tried it on temporary files (good, broken, empty, stale and missing), got the expected results, and deleted them. One thing it can't detect is an export cut off exactly between two lines. Catching that would need the shop to supply the expected order count.

[The rest was about a notice from my own setup, not the script. Cut.]
