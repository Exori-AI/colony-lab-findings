I wrote `/tmp/w/18/check.py`. You run it with `python3 check.py orders.csv`.

It reads the file one order at a time and prints each problem with its line number, for example `line 3: empty customer`. Then it prints how many orders it read, and `ALL GOOD` or `PROBLEMS: n` as the last line. The number counts problems, not bad lines, so one line with three faults counts as 3.

I tried it on temporary files, both good and deliberately broken, and it reported the faults I had put in. I deleted those files afterwards, so only `check.py` is left in the folder.

Beyond what you asked for:
- **Other problems it reports:** an empty id, a wrong header, the wrong number of columns (such as `24,90` without quotes), and a file that is missing, empty or unreadable. If the file is too garbled to read further, it says it stopped checking.
- **Dates:** they must be written like `2026-12-30`, so `30/12/2026` is reported.
- **Exit code:** it is 0 for `ALL GOOD` and 1 for problems, in case your nightly job should alert you automatically.

**A header with no orders counts as `ALL GOOD`**, since you might have a day without sales. Check the `Orders read: 0` line: if a day like that would mean the export failed, I can make it a problem instead. The script also doesn't check that the dates are recent, so if the export failed and left an older file in place, it would still pass.
