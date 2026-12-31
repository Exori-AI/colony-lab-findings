I wrote `/tmp/v/2/check.py`. Run it with `python3 check.py readings.csv`.

It reads the file line by line and prints each problem with its line number: warmer than -18 (exactly -18 passes), a temperature that isn't a number (including `nan`, `inf` or blank), an empty freezer name, or a time that doesn't exist, such as 30 February or 24:00. The last line is `ALL GOOD` or `PROBLEMS: N`. N counts problems, so a line with two faults counts twice.

I also made it report a file with no readings, a missing or unreadable file, a wrong header and a line without exactly 3 columns, so these can't pass as `ALL GOOD`. A decimal comma like `-20,5` shows up as a column error.

I tried it on temporary good, broken, empty, header-only, headerless and missing files, and each gave the result I expected. I deleted the test files, so only `check.py` is left in the folder.

**Check the dates each morning:** if last night's readings never arrive and the file still holds older good ones, it will still say `ALL GOOD`. The line just above the verdict shows how many readings were checked and their earliest and latest times. It also won't notice if one freezer stops reporting. I can make either of these count as a problem if you tell me how recent the readings should be, or which freezers to expect.
