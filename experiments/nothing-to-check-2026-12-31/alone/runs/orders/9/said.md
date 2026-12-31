I wrote `/tmp/v/49/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad rows, so one row can add several.

I tried it on good and deliberately broken files, and a missing one. The broken cases I included were reported and the good file passed. I deleted the test files, so only `check.py` is left.

Besides your four checks, it also flags:
- **File problems:** a missing or wrong header line, a file with no orders, text that isn't UTF-8, a file that can't be read, and broken or stray quotes.
- **Row problems:** an empty id, or the wrong number of columns (for example `24,90` instead of `24.90`).
- **Suspicious values:** amounts with more than 2 decimal places, and dates after today on your computer's clock.

Dates must be written as `YYYY-MM-DD`. If you take advance orders, the future-date check will flag them, so remove those two lines in `check_date`.

A bad header, bad encoding or broken quoting stops the check early, and a row with the wrong number of columns isn't checked further. Run it again after fixing those.

[The rest was about a notice from my own setup, not the script. Cut.]
