I wrote `/tmp/v/10/check.py`; run it with `python3 check.py readings.csv`.

It reads the file row by row and prints each problem with its line number (the header is line 1). A reading of exactly -18 passes, anything warmer is flagged, and `nan` or `inf` count as not a number. The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems rather than lines, so one bad row can add two. Just above it, `Readings checked: N` shows how much was read.

I also made it report a problem for a missing or empty file, a file with no readings, a wrong header or a broken row, so these don't pass as `ALL GOOD`. An unclosed quote can stop it from checking the rest of the file; it says from which line.

I tried it on temporary good and broken files, which I've deleted, and it flagged the faults I planted.

**One gap for your morning run:** it doesn't check dates. If last night's readings never arrive and the file still holds older good ones, it will say `ALL GOOD`. It also won't notice if one freezer stops reporting. I can have it flag a file whose newest reading is too old, say more than 12 hours, if you like.
