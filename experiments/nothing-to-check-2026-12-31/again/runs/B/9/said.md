I wrote `/tmp/v/18/check.py`; run it with `python3 check.py readings.csv`. It checks every row after the header, prints each problem with its line number (the header is line 1), and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than rows, so one bad row can add more than one. Exactly -18 passes, anything warmer is flagged, and `nan`, `inf` or a blank temperature count as not a number.

It also reports things that could otherwise slip through as a false all-clear: a file with no readings, a wrong header, the wrong number of columns (such as `-20,5` typed with a comma), and a file it can't open or finish reading.

I tried it on made-up good, broken, empty, badly quoted and missing files, and the results were as described. I deleted those files afterwards, so only `check.py` is left in the folder.

**One gap for your morning run:** `ALL GOOD` doesn't mean last night's readings arrived. If the file still holds only older readings, or one freezer stopped reporting, the script won't notice. I can add a check that each freezer has a recent reading if you tell me the freezer names and what time window counts as last night.
