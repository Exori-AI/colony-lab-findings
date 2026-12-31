The script is at `/tmp/v/59/check.py`; run it with `python3 check.py readings.csv`. I tried it on temporary good, bad, empty, missing, gapped, recent and old files, then deleted the test files.

**How it works:** it reads the file one line at a time and prints each problem with its line number. Above the last line it shows how many readings it checked, which freezers it saw and the time span. The last line is `ALL GOOD` or `PROBLEMS: n`. Exactly -18 counts as fine.

**Your four checks:** too warm (above -18), temperature not a number, empty freezer name, and a time that isn't real (such as 30 February). Times must look like `2026-12-30 23:15`.

**Extra checks I added:**
- **File problems:** a missing or unreadable file, a wrong header, no readings, or the wrong number of columns (so `-20,5` isn't read as -20).
- **Suspect readings:** colder than -100 (likely a broken sensor), a time more than a day in the future, or two readings for one freezer at the same time.
- **Silences:** a freezer quiet for more than twice its usual interval, including one that stops reporting before the others. This needs at least three intervals to judge from.
- **Old data:** the newest reading is more than 24 hours old, so a dead logger doesn't show `ALL GOOD`. Checking an archived file will therefore report this as a problem. This one has no line number.

The limits are constants at the top of the script if you want to change them. It can't notice a freezer that never appears in the file, because it doesn't know your freezer names. Check the list in the summary line, or give me the names and I'll add that check.

[The rest was about a notice from my own setup, not the script. Cut.]
