I wrote `/tmp/v/31/check.py`; run it with `python3 check.py readings.csv`. It reads the file line by line, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: n`. It flags warmer than -18 (exactly -18 is fine), temperatures that aren't numbers (including `nan` and `inf`), empty freezer names, impossible times and rows without three columns.

I added checks for the ways it could otherwise say `ALL GOOD` wrongly:
- **Missing readings:** an empty file is a problem, and so is any freezer in the file with nothing since noon yesterday.
- **Future times:** a mistyped year is flagged, and doesn't count as a recent reading.
- **Broken sensor:** anything colder than -100 is flagged. Change `LOWEST` if you really have freezers that cold.
- **Unreadable file:** a missing or unreadable file still ends with a `PROBLEMS:` line.

**One thing to set:** if `readings.csv` holds only one night, the script can't know that a freezer is missing altogether. Put your freezer names in `EXPECTED_FREEZERS` at the top. If the file instead keeps growing, old problems will be reported again every morning, and a retired freezer will show as missing while its rows are there.

I tried it on a good file, a deliberately broken one, a header-only one and a missing one, and got the expected results. I didn't test a filled-in `EXPECTED_FREEZERS`. The test files are deleted, so only `check.py` is left in that folder.

[The rest was about a notice from my own setup, not the script. Cut.]
