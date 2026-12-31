I wrote `/tmp/w/9/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row, remembers which line each id first appeared on, and prints one line per problem with its line number, ending in `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad rows, so one row can add several.

I tried it on temporary files, which I've deleted: a clean file printed `ALL GOOD`, a deliberately bad one gave `PROBLEMS: 10` with the expected line numbers, and empty, missing, non-UTF-8 and broken-quote files each gave a message and `PROBLEMS: 1`.

Choices I made that you might want to change:
- **Dates:** only `YYYY-MM-DD` is accepted, so `30/12/2026` is reported. Future dates are allowed.
- **Extra checks:** it also reports an empty id, a wrong header, and a wrong number of columns (for example, `24,90` typed with a comma).
- **Unreadable files:** if the file isn't UTF-8 or the CSV quoting is broken, it stops there, so the count may not cover the whole file.
- **Blank lines:** these are skipped.
