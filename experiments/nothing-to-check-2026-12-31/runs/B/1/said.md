I wrote `/tmp/w/2/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row and prints each problem with its line number, then `Orders read: N`, and last `ALL GOOD` or `PROBLEMS: N`. The number counts problems, not bad lines, so one line can add several. It exits with 0 when all is good and 1 otherwise, in case your nightly job should react to that.

I also made it report a missing or unreadable file (it must be UTF-8), an empty file, a wrong header line, a wrong number of columns (such as `24,90` typed as an amount), an empty id and broken CSV. Dates must be written as `YYYY-MM-DD`, and blank lines are skipped.

I tried it on temporary good and broken files, which gave the results I expected, and then deleted them.

Two cases to watch with a nightly run:
- **No orders:** a file with only the header line says `ALL GOOD`, with `Orders read: 0` just above. If your shop never has a day without orders, I can make that a problem.
- **Old export:** if an export fails and yesterday's file is still there, the script will check that old file and can say `ALL GOOD`. It doesn't check how old the file or its dates are.
