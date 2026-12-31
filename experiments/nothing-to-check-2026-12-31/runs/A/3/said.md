I wrote `/tmp/w/5/check.py`; run it with `python3 check.py orders.csv`.

It reads the file row by row, remembers which line each id first appeared on, and checks the customer, amount and date. Each problem is printed as `Line N: ...` (the header is line 1), and the last line is `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad rows, so one row can add several.

I tried it on temporary files: a clean one, one with deliberate errors, an empty one, a non-UTF-8 one and a missing path. Each gave the expected result, and I deleted the test files afterwards.

Choices I made that you might want to change:
- **Dates** must be written `YYYY-MM-DD`, as in your example, so `30/12/2026` is reported.
- **Extra checks:** it also reports an empty id, a wrong header, and a row with the wrong number of columns (`24,90` as an amount splits into two). Blank lines are skipped.
- **Unreadable files:** if the header is wrong or the file can't be read to the end, it says why and ends with a `PROBLEMS` count, but the unread rows haven't been checked. If a spreadsheet export triggers a `utf-8` error, save it as "CSV UTF-8".
