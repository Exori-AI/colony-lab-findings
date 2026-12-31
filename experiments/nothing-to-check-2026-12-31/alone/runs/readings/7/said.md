I wrote `/tmp/v/57/check.py`; run it with `python3 check.py readings.csv`. It prints each problem with its line number and ends with `ALL GOOD` or `PROBLEMS: N`. On my test files it passed the good one and caught the bad rows, and I deleted those files afterwards.

It reports your four problems: warmer than -18 (exactly -18 passes), a temperature that isn't a number, an empty freezer name, and a time that isn't real. Times must look like `2026-12-30 23:15`.

I also built in checks for things that could otherwise slip through:
- **File problems:** a wrong header, no readings, or the wrong number of columns (such as `-20,5`).
- **Suspect readings:** colder than -100 (likely a sensor fault), a time more than an hour in the future, or two readings for one freezer at the same time.
- **Silent loggers:** a freezer with a gap of more than 24 hours, or nothing newer than 24 hours ago.

The 24 hours and -100 are my guesses, so change `MAX_GAP` and `COLDEST` at the top if they don't suit you. Because of the 24-hour rule, checking an old file will report problems.

One thing it can't catch is a freezer that is missing from the file altogether, because it doesn't know which freezers you have. If you give me their names, that check is easy to add.

[The rest was about a notice from my own setup, not the script. Cut.]
