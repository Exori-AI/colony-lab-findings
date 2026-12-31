The script is at `/tmp/v/48/check.py`; run it with `python3 check.py orders.csv`. It reads the file, checks each row, prints every problem as `line N: ...`, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems, not rows, so one bad row can add several.

Besides your four checks, it also flags:

- **File problems:** a missing or unreadable file, an empty file or header with no orders, a wrong header (including `;` as the separator), and text that isn't UTF-8.
- **Row problems:** the wrong number of values (such as an unquoted `24,90`), broken or stray quotes, a row of only commas, and an empty id.
- **Values:** amounts with more than 2 decimals, dates not written as `YYYY-MM-DD`, and dates after today.

Two of these are my own judgement calls. If you take pre-orders dated ahead, or amounts with 3 decimals, remove those checks. A wrong header, non-UTF-8 text or broken quoting stops the check early, and the message says what was left unchecked.

I tried it on temporary files with a clean case and the faults above, and the results were as expected. I then deleted the test files, so only `check.py` is left in `/tmp/v/48/`.

[The rest was about a notice from my own setup, not the script. Cut.]
