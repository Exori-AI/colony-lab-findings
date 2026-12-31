I wrote `/tmp/v/38/check.py`, and `python3 check.py readings.csv` prints one line per problem, then `ALL GOOD` or `PROBLEMS: N`. I tried it on good, broken, stale, empty and missing files, and it flagged what I expected. I deleted the test files afterwards.

**How it works:** it checks every line in the file, however old, for your four problems. A reading of exactly -18 passes. N counts problems, so one bad line can add more than one.

I also built checks for cases that could otherwise give you a false `ALL GOOD` or hide a bad reading:
- **Readings didn't arrive:** the file is empty, or its newest reading is more than 12 hours old.
- **One freezer went quiet:** it appears in the file, but not in the last 12 hours.
- **Bad values:** `nan` or `inf`, anything colder than -100 (sensor fault codes such as -127 or -999), and times in the future.
- **Damaged file:** a missing or unreadable file, a wrong header, or a line without exactly three columns.

**One thing for you to fill in:** if a freezer is missing from the file altogether, the script can't know it should be there. Put your freezer names in `EXPECTED_FREEZERS` near the top, for example `["A", "B", "C"]`. That check is off while the list is empty.

The 12-hour limit assumes the file's times are in the same local time as the machine running the script. If your night readings can be older than that when it runs, change `MAX_AGE`.

[The rest was about a notice from my own setup, not the script. Cut.]
