I wrote `/tmp/v/46/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`, counting every problem even when one line has several. I tried it on good and broken sample files, got the expected results, and deleted the samples.

Besides your four checks, it also flags things that could otherwise slip through or confuse the results:
- an empty id, a wrong number of columns (such as `24,90` as an amount), or a row running over several lines
- an empty file, a header with no orders, or a missing or wrong header
- a file that isn't UTF-8, is broken as CSV, or can't be opened

Dates must be written `YYYY-MM-DD`, and **a date after today is flagged**, to catch year typos. If you take future-dated orders, delete the two lines containing `parsed > date.today()` and `is in the future`.

If it says `nothing else was checked`, `nothing was checked` or `the rest of the file was not checked`, fix that problem and run it again, because the count won't include anything it didn't reach.

[The rest was about a notice from my own setup, not the script. Cut.]
