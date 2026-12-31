I wrote `/tmp/w/7/check.py`; run it as `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad lines, so one line with three faults counts as 3.

I tried it on temporary files covering a clean file, each kind of error you listed, a stray quote, a missing header, an empty file, a non-UTF-8 file and a missing file. The results were as expected, and I deleted the test files afterwards, leaving only `check.py`.

Choices I made that you might want to change:
- **Dates** must be written `YYYY-MM-DD`, like your example, so `30/12/2026` is reported as a problem.
- **Amounts** need a decimal point, so `1,50` is flagged (unquoted, it shows up as one column too many).
- **Extra checks:** it also reports an empty id and a wrong number of columns. Blank lines are ignored.
- **Unreadable rows:** if the header line is missing or wrong, no rows are checked. Broken quoting or non-UTF-8 text stops the check partway. In those cases the count doesn't cover the whole file, and the message above it says so.
