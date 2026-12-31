I wrote `/tmp/v/53/check.py`, and you run it as you described: `python3 check.py readings.csv`.

It reads the file row by row and prints each problem with its line number, ending with `ALL GOOD` or `PROBLEMS: N`. It flags your four cases: warmer than -18 (exactly -18 passes), a temperature that isn't a number, an empty freezer name, and a time that isn't real. Times should look like `2026-12-30 23:15`, with seconds optional.

I also built in checks for things that could otherwise give a misleading result:
- **Bad files:** rows without exactly 3 columns (such as `-20,5`), a wrong header, no readings, or a file that can't be read.
- **Suspicious values:** anything colder than -50 (likely a sensor fault) and times more than an hour in the future.
- **Missing readings:** a gap of more than twice a freezer's usual interval, a freezer that stops logging while others continue, or no reading in the last 24 hours. This means an old file will report a problem.

The -50, 24-hour and twice-the-interval limits are my own choices, and you can change them at the top of the script. The gap and stopped-logging checks need at least four readings from a freezer at different times, and a freezer that is missing from the file altogether isn't noticed.

I tried it on a good file, a broken one, a header-only one and a missing one, and each gave the expected verdict. I then deleted the test files, so only `check.py` is in the folder. After those runs I changed only the wording of the "cannot read the file" message and rechecked that one.

[The rest was about a notice from my own setup, not the script. Cut.]
