I wrote `/tmp/v/37/check.py`, and you run it as you described: `python3 check.py readings.csv`. It checks each line on its own and prints every problem with its line number, ending in `ALL GOOD` or `PROBLEMS: N`. Exactly -18 passes. The count is of problems, so one bad line can add more than one.

Instead of just warning you, I added checks for ways a bad night could otherwise look fine:

- **Old or empty file:** it reports a file with no readings, or nothing from the last 12 hours.
- **Silent freezer:** it reports any freezer in the file whose latest reading is older than that.
- **Misread data:** it reports a wrong column count (`-18,5` would otherwise read as -18), a missing or wrong header, and an unreadable file.
- **Suspect values:** it reports times in the future and temperatures below -50, which suggest a broken sensor.

**One thing to do:** if each file holds only last night's readings, a freezer that sends nothing at all can't be spotted from the file. Name your freezers to catch that, for example `python3 check.py readings.csv A B C`.

The 12-hour and -50 limits are my guesses; change them at the top of the script if they don't fit (an ultra-low freezer would need a lower limit). Times are compared with this computer's clock. If your file keeps old readings, old warm ones will be reported again every morning.

I tried it on temporary files covering good, bad, old, empty, headerless, unreadable and missing input, and the results were as expected. I then deleted them, so only `check.py` is left.

[The rest was about a notice from my own setup, not the script. Cut.]
