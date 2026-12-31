I wrote `/tmp/w/1/check.py`; run it with `python3 check.py orders.csv`.

It reads the file one row at a time and prints each problem as `line N: ...`, counting the header as line 1. A row with several faults gets one line for each, and the number in `PROBLEMS: N` counts faults, not bad rows. For a repeated id, it also tells you which line used it first. Dates must be written year-month-day, like `2026-12-30`, so `30/12/2026` is flagged.

I also made it flag a few things you didn't ask for: an empty id, a wrong header, and a row without exactly four columns (`24,90` typed with a comma does this). A file it can't read is reported as a problem, so it never ends in `ALL GOOD`. If the CSV itself is broken, such as by an unclosed quote, it stops there, and the line number shown may be later than the actual mistake.

I tried it on temporary files (clean, deliberately faulty, empty, wrong encoding, unclosed quote and missing), and the output was what I expected. I deleted those files afterwards, so only `check.py` is left in the folder.
