I wrote `/tmp/w/12/check.py`; run it with `python3 check.py orders.csv`. It reads the file and prints each problem with its line number (the header is line 1), then how many order rows it read, then `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad lines, so one row with an empty customer and a bad date counts as 2.

Besides your four checks, it reports an empty id, the wrong number of columns (such as `24,90` written as an amount), a wrong header, and a file that is missing, empty, not UTF-8 or broken as CSV. It stops reading at broken CSV or non-UTF-8 text. Dates must be written as `YYYY-MM-DD`, and the exit code is 0 for all good and 1 otherwise, in case your nightly job should act on it.

I tried it on temporary good and bad files, which I then deleted, and the output was what I expected.

Two limits matter for a nightly run:
- **No orders:** a file with only the header says `ALL GOOD`, with `Order rows read: 0` above it, because I assumed a day without orders is possible. If it isn't, that should count as a problem.
- **Old file:** if the export fails and leaves an earlier file in place, the script will still pass it, and duplicate ids are only checked within the one file. I can add a check that the file or its order dates are current if you tell me which dates an export should contain.
