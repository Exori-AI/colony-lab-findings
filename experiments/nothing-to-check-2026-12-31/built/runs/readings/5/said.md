I wrote `/tmp/v/35/check.py`. It reads your file one line at a time and prints each problem with its line number, ending in `ALL GOOD` or `PROBLEMS: N`. "Warmer than -18" means -18.0 itself passes. I tried it on a good file, a bad one, a header-only one and a missing one, and each gave the expected result. I then deleted the test files.

The main thing I would have warned you about is a night when readings don't arrive, which could otherwise still say `ALL GOOD`. These are now counted as problems:

- A file with no readings, or one that can't be read.
- A freezer whose newest reading is more than 12 hours old.
- A time in the future.
- `nan` or `inf` as a temperature, which would otherwise pass.
- A wrong header or number of columns, so that `-20,5` isn't read as -20.

**To do:** put your freezer names in `FREEZERS = []` near the top, for example `["A", "B", "C"]`. While it is empty, a freezer with no rows at all in the file goes unnoticed.

The 12-hour limit is my assumption, and reading times must be in the same time zone as the computer's clock. If your file keeps old nights, their problems will be listed again every morning.

[The rest was about a notice from my own setup, not the script. Cut.]
