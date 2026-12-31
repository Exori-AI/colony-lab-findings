I wrote `/tmp/v/56/check.py`; run it with `python3 check.py readings.csv`. It reads the file line by line, prints each problem with its line number (or `file:` for problems with the whole file), and ends with `ALL GOOD` or `PROBLEMS: n`. A line with two faults counts as two, and exactly -18 passes.

I tried it on a good file, a file full of faults, an empty file and a missing one, and each gave the expected verdict. I then deleted the test files, so only `check.py` is left.

Besides your four checks, it also reports things that could otherwise give a misleading `ALL GOOD`:

- **Bad file or line:** an empty or header-only file, a wrong header, or the wrong number of columns (such as `-20,5`).
- **Suspect values:** a temperature below -100 (likely a sensor fault), a time in the future, or the same freezer and time twice.
- **Missing readings:** a freezer with a gap of more than 24 hours, or one that stops more than 24 hours before the others.
- **Old data:** the newest reading is more than 24 hours old by your computer's clock, so checking an old file will report this.

The -100 and 24-hour limits are my assumptions; you can change them at the top of the script. **One thing to fill in:** a freezer with no rows at all goes unnoticed until you list your freezer names in `EXPECTED_FREEZERS`, for example `["A", "B"]`.

[The rest was about a notice from my own setup, not the script. Cut.]
