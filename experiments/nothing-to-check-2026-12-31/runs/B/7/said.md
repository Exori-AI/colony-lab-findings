I wrote `/tmp/w/14/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row and prints each problem with its line number, then `Orders checked: N`, then `ALL GOOD` or `PROBLEMS: n` as the last line. The count is of problems, not bad lines, so one line with three faults counts as 3.

Besides your four checks, it also reports an empty id, a wrong header, a wrong number of columns (such as `24,90` without quotes), and a file that is empty, missing or unreadable. Dates must be written as `2026-12-30`, and it exits with status 1 when there are problems, in case you want your nightly job to react to that.

I tried it on temporary files containing good rows, bad rows, a stray quote, an empty file, a header with no orders and a missing file. The results were as expected, and I deleted the test files afterwards, leaving only `check.py`.

**One thing to decide:** a file with the header but no orders currently gives `ALL GOOD`, with `Orders checked: 0` on the line above. If your shop never has a day without orders, that probably means the export failed, and I can make it count as a problem.
