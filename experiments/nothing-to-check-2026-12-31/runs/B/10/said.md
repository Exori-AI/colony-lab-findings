I wrote `/tmp/w/20/check.py`, and you run it with `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number (the header is line 1), then `Orders checked: N`, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems, not bad lines, so one row can add several.

I tried it on temporary files (good rows, bad rows, an empty file, a header only, a broken quote, a non-UTF-8 file and a missing file), and each gave the expected result. I deleted them afterwards.

Beyond what you asked for:
- **Other problems it reports:** an empty id, the wrong number of columns (for example `24,90` as an amount), a wrong header, and a file it can't read. Dates must be written as `YYYY-MM-DD`.
- **Empty days:** a completely empty file counts as a problem, but a header with no orders is `ALL GOOD`. If your shop never has a day without orders, check the `Orders checked` line or ask me to flag zero too.
- **Exit code:** it is 0 for all good and 1 otherwise, if you later want the nightly job to alert you.

It doesn't check that the file is today's. If an export fails and leaves yesterday's file in place, that file can still pass as `ALL GOOD`.
