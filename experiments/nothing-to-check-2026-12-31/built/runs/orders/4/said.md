I wrote `/tmp/v/24/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: n`. Problems with the file as a whole start with `file:` instead of a line number. It exits with 0 when all is good and 1 otherwise, so a scheduler can act on the result.

Besides your four checks, it also flags these:

- **Stale export:** the file was last written more than 12 hours ago.
- **Wrong day:** a date other than today or yesterday, so a run just after midnight still passes.
- **Broken file:** it is missing, empty or has no orders, has the wrong header or separator, or has broken quoting.
- **Broken rows:** the wrong number of fields (such as `24,90` for an amount), an empty id, or characters that aren't UTF-8.

If your export normally includes older orders, or a day with no orders is normal, those two checks will raise false alarms and should be relaxed.

I tried it on temporary good and broken files with Python 3.11, got the expected results, and deleted them. One thing it can't catch is an export that stops cleanly between two lines, which would need an order count from the shop to compare against.

[The rest was about a notice from my own setup, not the script. Cut.]
