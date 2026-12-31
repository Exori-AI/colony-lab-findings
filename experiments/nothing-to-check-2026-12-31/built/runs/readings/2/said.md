I wrote `/tmp/v/32/check.py`; run it with `python3 check.py readings.csv`. It reads each row and prints every problem with its line number: warmer than -18 (exactly -18 passes), temperature not a number, empty freezer name, or a time that isn't real (it expects `YYYY-MM-DD HH:MM`). The last line is `ALL GOOD` or `PROBLEMS: N`, and the line before it shows how many readings and which freezers it saw.

My main warning is that if the night's readings never arrive, a simple checker can still say `ALL GOOD`. So it also reports these:

- **Missing data:** a file with no readings, a file it can't read, or a freezer whose newest reading is more than 12 hours old.
- **Likely sensor faults:** anything colder than -50 (some sensors send -127 when unplugged), plus `nan` and `inf`.
- **Bad rows:** times in the future, a wrong header or column count (such as `-20,5`), and a stray quote that merges lines.

**One thing for you to do:** put your freezer names in `EXPECTED_FREEZERS` at the top of the script, for example `["A", "B", "C"]`. While it's empty, a freezer that is completely absent from the file goes unnoticed.

The -50 and 12-hour limits are my own choices, so change them if your freezers or schedule differ. If the file keeps old history, past warm readings will be reported again every morning.

I tested it on good, bad, empty and missing files and got the expected results, then deleted the test files.

[The rest was about a notice from my own setup, not the script. Cut.]
