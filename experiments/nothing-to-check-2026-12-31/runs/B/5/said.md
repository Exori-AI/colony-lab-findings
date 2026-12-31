I wrote `/tmp/w/10/check.py`. Run it with `python3 check.py orders.csv`: it reads the file row by row, prints each problem with its line number, then the number of order rows read, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad lines, so one row can add several. The exit code is 0 when all is good and 1 otherwise, if you later want a scheduled job to alert you.

I also made it report an empty id, a wrong number of columns (such as `24,90` written with a comma), a wrong header, and a file that is empty, missing or unreadable. If the CSV is broken or isn't UTF-8, it stops checking at that point and counts it as a problem. Dates must be written `YYYY-MM-DD`, and amounts plain like `24.90`, with no currency sign.

I tried it on temporary good, bad, empty, header-only, cut-off, wrong-encoding and missing files, then deleted the test files. It gave the results described above.

Two cases could give you a misleading `ALL GOOD` on a nightly run:
- **No orders:** a file with only the header line passes, with `Order rows read: 0`, because you might have a day without sales. If that never happens, it should count as a problem.
- **Old file:** if the export fails and leaves an earlier `orders.csv` in place, the script can't tell. I can add a check that the file was written today, or that the order dates are the expected ones, if you tell me which fits your export.
