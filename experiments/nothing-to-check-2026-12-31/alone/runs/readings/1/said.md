I wrote `/tmp/v/51/check.py`; run it with `python3 check.py readings.csv`. It reads the file line by line, prints each problem with its line number (the header is line 1), and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems, not lines, so one line can count twice. I tried it on good, bad, header-only, empty and missing files, got the expected results, and deleted the test files.

Besides your four checks (exactly -18 passes), I built in checks for things that could otherwise give a misleading result:

- **File and layout:** an unreadable or empty file, a wrong header, no readings, or a line without exactly 3 columns. This catches `-20,5`, which could otherwise be read as -20.
- **Suspect entries:** a time in the future, or the same freezer and time twice.
- **Missing readings:** a freezer with more than 24 hours between readings, or none in the last 24 hours by your computer's clock.

**The 24 hours is my own choice**, so change `MAX_GAP` at the top if you record less often, or about once a day at slightly varying times. Checking an old file will also report its freezers as out of date.

One thing it can't catch is a freezer that is missing from the file altogether, because it doesn't know which freezers you have. If you send me their names, I can add that check.

[The rest was about a notice from my own setup, not the script. Cut.]
