I wrote `/tmp/v/43/check.py`, and `python3 check.py orders.csv` prints each problem as `line N: ...`, ending with `ALL GOOD` or `PROBLEMS: N`. `N` counts problems rather than bad lines, so one row can add more than one, and the exit code is 0 when all is good and 1 otherwise. I ran it on temporary good and broken files, the output was as expected, and I deleted them.

Besides your four checks, it also flags:
- **File problems:** a missing or wrong header, a file with no orders, an unreadable file, text that isn't UTF-8, and broken quoting.
- **Row problems:** an empty id, a wrong number of fields (such as `24,90` as an amount), a row of only commas, and a line break inside a field.
- **Suspicious values:** amounts with more than two decimals, and dates after today (easy to mistype around New Year). If you take future-dated orders, delete the `if parsed > date.today()` check and the line under it.

Dates must be written `YYYY-MM-DD`. A wrong header or badly broken quoting stops the check early, and the message says so, so fix that and run it again.

[The rest was about a notice from my own setup, not the script. Cut.]
