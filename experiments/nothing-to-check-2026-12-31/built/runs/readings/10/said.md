I wrote `/tmp/v/40/check.py`, and you run it with `python3 check.py readings.csv`. It prints each problem with its line number and ends with `ALL GOOD` or `PROBLEMS: n`. Exactly -18 passes, anything warmer is flagged, and the exit code is 0 or 1. I tried it on temporary good, bad, empty, broken and missing files, got the expected results, and then deleted them.

The main risk was a false `ALL GOOD`, so it also flags these:
- **Missing or old readings:** an empty or unreadable file, or a freezer whose newest reading is over 12 hours old.
- **Values that could slip through:** `-20,5` (which would read as -20), `nan` or `-inf`, anything below -100 (sensor codes such as -127), and times in the future.

**One thing for you to fill in:** a freezer that is missing from the file altogether can only be caught if the script knows its name. Put your names in `EXPECTED_FREEZERS` near the top, for example `["A", "B"]`; it is empty now, so that check is off.

The age check compares the readings with your computer's clock, so both need to be in the same time zone. If `readings.csv` keeps older nights, their problems will show up again every morning.

[The rest was about a notice from my own setup, not the script. Cut.]
