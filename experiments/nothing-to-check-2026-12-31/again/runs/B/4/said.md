I wrote `/tmp/v/8/check.py`, and you run it with `python3 check.py readings.csv`. It reads the file a line at a time and prints each problem with its line number, counting the header as line 1. The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems, so one bad line can count more than once. Exactly -18 passes.

I also made it report these, so they can't slip through as `ALL GOOD`:
- a file with no readings, or one that can't be opened
- a wrong header
- `nan` or `inf` as a temperature
- the wrong number of columns, such as `-17,5` typed with a comma

I tried it on a good file, a file with deliberate mistakes, a header-only file and a missing file. Each gave the expected result, and I deleted the test files afterwards.

**`ALL GOOD` doesn't mean last night's readings arrived.** It only means nothing is wrong with the lines in the file. If the morning's update fails and yesterday's file is still there, or one freezer stops reporting, it can still say `ALL GOOD`. If you want that covered, I can add a check that each freezer you name has a reading from the last so many hours.
