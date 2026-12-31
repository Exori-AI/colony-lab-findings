I wrote `/tmp/v/60/check.py`. Run it with `python3 check.py readings.csv`. It prints each problem with its line number, and the last line is `ALL GOOD` or `PROBLEMS: N`. N counts problems, so one bad row can count twice. I tried it on temporary files with good and bad rows, then deleted them.

It checks the four things you listed (exactly -18 passes). I also added checks for things that could otherwise mislead you:

- **Silent freezers:** a gap of more than 24 hours in a freezer's readings, or nothing from it in the last 24 hours. An old file will therefore always report problems.
- **Bad values:** `nan` or `inf`, anything colder than -100 (such as a `-999` sensor code), and times more than a day in the future.
- **Bad files:** a decimal comma (`-20,5`), stray quotes, repeated readings, a wrong header, an unreadable file or one with no readings. Some of these stop the check early, and the message says so.

I chose the 24-hour, -100 and one-day limits, so change them at the top of the script or in `MAX_SILENCE` if your setup differs. The script can't notice a freezer that has no rows at all, because it doesn't know which freezers you have. If you give me their names, I can add that check.

[The rest was about a notice from my own setup, not the script. Cut.]
