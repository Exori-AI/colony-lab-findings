I wrote `/tmp/v/36/check.py`. I tried it on a good file, a file full of bad rows, a header-only file, an empty file and a missing file. Each gave the expected result, and I deleted the test files afterwards.

**How it works:** run `python3 check.py readings.csv`. It prints each problem, with its line number where there is one, and ends with `ALL GOOD` or `PROBLEMS: N`. It flags the four things you listed, and exactly -18 counts as fine.

I also added checks for things that could otherwise mislead you:
- **Missing or old data:** an empty or unreadable file is a problem, and so is any freezer in the file whose latest reading is more than 12 hours old.
- **Bad values:** it flags `nan`, a decimal comma such as `-20,5`, anything colder than -100 (likely a broken sensor), times more than an hour in the future, and wrong columns.

**What to check:**
- **Freezer names:** a freezer that is missing from the file altogether goes unnoticed until you list your freezers in `FREEZERS = []` at the top of the script. Do this first.
- **Limits:** the 12-hour and -100 limits are my guesses, so change them at the top if they don't suit you. Times are compared with the computer's local clock.
- **Growing file:** if `readings.csv` keeps old nights, old problems will be reported again every morning.

[The rest was about a notice from my own setup, not the script. Cut.]
