I wrote `/tmp/v/6/check.py`, using only the standard library. Run it with `python3 check.py readings.csv`.

It reads the file one line at a time and prints each problem with its line number; the header is line 1. A temperature of exactly -18 passes, while `nan` and `inf` count as not a number. Times must look like `2026-12-30 23:15`. It also flags a wrong header, the wrong number of columns (such as `-20,5`), a file it can't read and a file with no readings, so none of those shows `ALL GOOD`. The last line counts problems rather than bad lines, so one line can add two.

I tried it on a good file, a deliberately broken one, a header-only one, a missing file and no argument, and each gave the expected result. I then deleted the test files, leaving only `check.py`.

**One gap for your morning run:** it doesn't check how recent the readings are. If last night's readings never arrive and yesterday's good file is still there, it will say `ALL GOOD`. The same applies if one freezer stops reporting while the others carry on. If you want, I can add a check that each freezer has a reading from last night; I'd need the list of freezer names and the hours that count as "last night".
