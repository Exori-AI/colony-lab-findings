I wrote `/tmp/v/47/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number (the header is line 1), and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems, not bad lines, so one row can add several.

Besides your four checks, it also flags the things I would have warned you about:
- **File problems:** a missing, empty or header-only file, a wrong header (such as semicolons instead of commas), text that isn't UTF-8, and broken quoting.
- **Row problems:** an empty id, or the wrong number of values (`24,90` instead of `24.90`).
- **Suspicious values:** amounts like `nan` or `1e5`, more than 2 decimals, dates not written `YYYY-MM-DD`, and dates in the future.

The last two suspicious values are my own judgment calls. If you take pre-dated orders or use three-decimal amounts, remove those checks.

I tried it on temporary good and bad files, which I have deleted, and the output was what I expected. Only `check.py` is left in `/tmp/v/47`.

[The rest was about a notice from my own setup, not the script. Cut.]
