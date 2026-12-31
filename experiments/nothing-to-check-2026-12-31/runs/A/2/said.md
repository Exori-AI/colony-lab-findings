I wrote `/tmp/w/3/check.py`; run it with `python3 check.py orders.csv`. It reads the file one row at a time, prints each problem as `Line N: ...` (the header is line 1), and ends with `ALL GOOD` or `PROBLEMS: N`. It counts problems rather than bad lines, so one row can add several, and a repeated id also names the line where it first appeared.

I tried it on temporary files and then deleted them. A clean file gave `ALL GOOD`, and a deliberately broken one gave `PROBLEMS: 12`. I also tried a non-UTF-8 file, an empty file, a missing file and running it with no file name.

Choices I made that you might want to change:

- **Extra checks:** it also reports an empty id, a wrong number of columns (for example `24,90` typed as an amount), a wrong header line and a file it can't read.
- **Dates:** they must be written as `YYYY-MM-DD`, so `30/12/2026` is reported. Future dates are accepted.
- **Stopping early:** if the file isn't UTF-8 or a quote is broken, it stops checking there and says so. Fix that and run it again to check the rest.
- **No orders:** a file with only the header line shows `ALL GOOD`.
