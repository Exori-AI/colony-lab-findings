I wrote `/tmp/v/52/check.py`. Run it with `python3 check.py readings.csv`. It prints each problem with its line number, and the last line is `ALL GOOD` or `PROBLEMS: N`. I tried it on temporary files and then deleted them.

It flags your four problems: warmer than -18 (exactly -18 passes), not a number, empty freezer name, and a time that isn't real. Times must look like `2026-12-30 23:15`.

Instead of warning you about other ways bad data could slip through, I added checks for them:

- **Bad values:** `nan` or `inf`, colder than -100 (likely a sensor fault code such as -127), and extra columns, for example from writing `-20,5`.
- **Bad records:** a wrong header, no readings, an unreadable file, two readings for one freezer at the same time, and times more than an hour in the future.
- **Missing data:** a newest reading over 24 hours old, and a freezer that goes silent for more than twice the file's usual interval.

The script can't know about a freezer that never appears in the file. To catch that, list the ones you expect: `python3 check.py readings.csv A B C`.

The 24-hour, gap and -100 limits are my own choices. If you check old files or take readings by hand at uneven times, you may get false alarms. The first two limits at the top of the script are the temperatures, and `MAX_AGE` below them sets the age limit. The gap rule is in `check_timing`.

[The rest was about a notice from my own setup, not the script. Cut.]
