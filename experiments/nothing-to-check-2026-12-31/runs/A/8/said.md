I wrote `/tmp/w/15/check.py`; run it with `python3 check.py orders.csv`.

It reads the file one row at a time and prints each problem with its line number, remembering where each id first appeared so a repeat points back to it. Amounts must be ordinary numbers of zero or more (`nan` and `inf` are rejected), and dates must be real dates written as `YYYY-MM-DD`. The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems rather than bad lines, so one row can add several.

I also made it report a few things you didn't ask for:
- an empty id
- a wrong number of columns (for example, `24,90` typed with a comma)
- a wrong header
- a file that is missing, empty, not UTF-8 or has broken quoting

With broken quoting it stops at that line, so fix it and run again to check the rest. A file with only the header counts as `ALL GOOD`.

I tried it on temporary good and bad files, including a repeated id, 30 February, a negative amount and an unclosed quote, and each was reported as expected. I then deleted the test files, so only `check.py` is left in the folder.
