I wrote `/tmp/v/20/check.py`. Run it as `python3 check.py readings.csv`.

It reads the file one line at a time and prints each problem with its line number, for example `line 2: too warm: -17.9 (freezer A, 2026-12-30 23:15)`. Exactly -18 counts as fine, and `nan` or `inf` count as not a number. It also flags lines with the wrong number of columns (such as `-20,5`), a wrong header, a file it can't read, and a file with no readings, so an empty file never says `ALL GOOD`. The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems, so one bad line can count twice. Just above it, `Readings checked: N` shows how many readings it looked at.

I tried it on temporary good, broken, header-only, stray-quote and missing files. Each gave the result I expected, and I deleted the test files afterwards.

**One limit for your morning run:** it doesn't check how recent the readings are. If last night's readings never arrive and the file still holds older good ones, it will say `ALL GOOD`. The same applies if one freezer stops reporting. If you want it to catch that, I can make it report a problem when a freezer has no reading since the previous evening; I'd need to know your freezer names and roughly when the readings are taken.
