I wrote `/tmp/v/21/check.py`; run it with `python3 check.py orders.csv`. It prints each problem with its line number, then `ALL GOOD` or `PROBLEMS: N`, and exits with 1 if there are problems, so a nightly job can act on that. I tried it on temporary files with good and bad data, then deleted them.

Besides your four checks (duplicate id, empty customer, bad or negative amount, impossible date), it also flags:

- **Broken files:** missing, empty, header only, wrong header, not UTF-8, wrong number of columns (such as `24,90` without quotes), a stray quote, or an empty id.
- **Old exports:** the newest order must be from today, or from yesterday if you run it before noon (by the machine's clock). This catches a failed export that left an older file behind.
- **Odd dates:** dates in the future, or more than one day older than the newest order in the file.

A day with no orders will show as a problem, and so will rerunning an old file later. Dates must be written `YYYY-MM-DD`, and amounts use a decimal point.

One thing it can't detect is an export cut off exactly between two lines, because the remaining file looks complete. Catching that would need the shop to export an order count to compare against.

[The rest was about a notice from my own setup, not the script. Cut.]
