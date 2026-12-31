I've written `/tmp/v/33/check.py`; run it with `python3 check.py readings.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. It exits with 0 or 1 to match. Exactly -18 counts as fine.

I tried it on a good file, a file full of faults, a header-only file, a file with a stray quote and a missing file, and each gave the expected result. I deleted the test files, so only `check.py` is left in that folder.

Besides your four checks, it also reports these, so that a bad night doesn't show as `ALL GOOD`:
- **Stale or empty data:** no readings at all, or a freezer whose newest reading is more than 18 hours old by the computer's clock.
- **Values that could slip through:** `nan` or `inf`, a decimal comma such as `-18,5`, a time in the future (such as a mistyped year), and anything colder than -100, which it treats as a sensor fault.
- **Unreadable files:** a wrong header, or a file that is missing or broken.

**One thing for you to fill in:** put your freezer names in `FREEZERS` near the top, for example `["A", "B"]`. Until you do, a freezer that is completely absent from the file goes unnoticed, because the script can't know it should be there.

It checks every row in the file, so if `readings.csv` keeps old nights, an old warm reading will be reported again each morning.

[The rest was about a notice from my own setup, not the script. Cut.]
