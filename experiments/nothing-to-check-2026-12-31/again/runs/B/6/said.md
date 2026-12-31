I wrote `/tmp/v/12/check.py`; run it with `python3 check.py readings.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. I tried it on temporary good and broken files, which behaved as expected, and then deleted them.

- **What counts:** exactly -18 is fine and anything warmer is flagged. `nan`, `inf` and blank temperatures count as not numbers. Times must look like `2026-12-30 23:15`, so a time with seconds would be flagged.
- **Count:** `N` counts problems, not lines, so one bad row can add two.
- **Extra checks:** so that a broken file doesn't pass as `ALL GOOD`, it also reports a file that is missing or has no readings, a missing header, the wrong number of columns (such as `-20,5`) and broken CSV.

**One gap for your morning run:** it doesn't check that the readings are from last night. If the export fails and yesterday's good file is still there, it will say `ALL GOOD`. It also won't notice if one freezer stops reporting. I can add a check for either; for the second, I'd need the list of freezer names.
