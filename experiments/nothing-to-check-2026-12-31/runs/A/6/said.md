I wrote `/tmp/w/11/check.py`; run it with `python3 check.py orders.csv`.

It reads the file one row at a time and prints each problem as `line N: ...`, counting the header as line 1, so one row can have several problems. The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems rather than bad rows. A repeated id is reported on its later line, along with the line where it first appeared.

I tried it on temporary files containing a clean set of rows, each kind of error, broken or empty input and a missing file. It gave the expected results, and I deleted those files afterwards.

Choices I made that you might want to change:

- **Strict formats:** dates must look like `2026-12-30`, and amounts must be plain numbers like `24.90`. So `30/12/2026`, `1,234.50`, `€5` and `1e3` are flagged. Zero is allowed.
- **Extra checks:** it also flags an empty id, a row without exactly four columns and a wrong header line. A wrong header stops the check there.
- **Unreadable files:** a missing file, one that isn't UTF-8 or one with a broken quote counts as a problem, so it never says `ALL GOOD`. The check stops at that point, so the count may be incomplete. If Excel saved your file in another encoding, re-save it as "CSV UTF-8".
