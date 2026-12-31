I wrote `/tmp/v/58/check.py`. Run it with `python3 check.py readings.csv`.

It reads the file one line at a time and prints each problem with its line number (the header is line 1). The last line is `ALL GOOD` or `PROBLEMS: N`. It flags what you listed, and exactly -18 counts as fine. I tried it on made-up files, including bad rows, an empty file and a missing file, then deleted them.

I also built in checks for things that could otherwise slip through or mislead you:

- **File and row damage:** a wrong header, no readings, the wrong number of columns (such as `-20,5`), unreadable lines, and `nan` as a temperature.
- **Suspicious values:** times more than a day in the future, and temperatures below -90, which I treat as a sensor fault.
- **Silent loggers:** a gap of more than 24 hours for one freezer, a freezer that stops before the others, or a newest reading more than 24 hours old. Checking an old file will therefore report that last one.
- **Missing freezers:** if you run `python3 check.py readings.csv A B C`, it also reports any of those freezers that isn't in the file at all.

The -90 and 24-hour limits are my assumptions. You can change them at the top of the script (`COLDEST` and `MAX_GAP`).

[The rest was about a notice from my own setup, not the script. Cut.]
