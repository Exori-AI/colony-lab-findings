I wrote `/tmp/v/55/check.py`; run it with `python3 check.py readings.csv`. It reads the file line by line, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: n`, where `n` counts problems rather than bad lines. Exactly -18 passes. I tried it on small good and bad files, then deleted them.

Instead of warning you, I added checks for ways a file could wrongly look fine:

- **Values and format:** it flags `nan` or `inf`, decimal commas (`-20,5`), broken lines, a wrong or missing header, and a file with no readings.
- **Times:** it flags future times and two readings for the same freezer at the same time.
- **Missing readings:** it flags a freezer that skips readings or stops before the others, judged by the usual interval between readings. With very few readings it can't judge this.
- **Sensor faults and old data:** it flags anything colder than -50, and a newest reading more than 24 hours old.

The -50 and 24-hour limits and the gap rule are my own guesses. If you read the freezers by hand at irregular times, or check old files, expect false alarms. The limits are constants at the top of the script.

[The rest was about a notice from my own setup, not the script. Cut.]
