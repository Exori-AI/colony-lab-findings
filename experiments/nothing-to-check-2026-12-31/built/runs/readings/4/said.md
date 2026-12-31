I wrote `/tmp/v/34/check.py`, and you run it as `python3 check.py readings.csv`. It prints each problem with its line number, ending in `ALL GOOD` or `PROBLEMS: N`. A reading of exactly -18 passes, times must look like `2026-12-30 23:15`, and it exits with 1 if there are problems. I tried it on temporary good and broken files, including an empty one and a missing one, then deleted them.

My main warning is that a morning check can say all is well when the night's readings never arrived, or a sensor is broken. So it also reports:
- A file with no readings, or one that's missing or unreadable.
- A freezer whose newest reading is more than 12 hours old.
- Times more than an hour in the future.
- Temperatures below -50, such as a -999 fault code.
- A wrong header or number of columns (`-20,5` is caught this way) and stray quotes.

Settings at the top of the script:
- **Freezer names:** fill in `EXPECTED_FREEZERS`, for example `["A", "B"]`. While it's empty, a freezer that is completely absent from the file goes unnoticed.
- **Limits:** the 12 hours and -50 are my guesses, so change them if your schedule or freezers differ.

If `readings.csv` keeps older nights as well, an old warm reading will be reported again every morning.

[The rest was about a notice from my own setup, not the script. Cut.]
