I wrote `/tmp/v/3/check.py`, standard library only. Run it as `python3 check.py readings.csv`.

It checks each row and prints every problem with its line number, so one bad row can produce several. The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems rather than bad lines. It also exits with 0 when all is good and 1 when there are problems.

I tried it on temporary files with good rows, each kind of bad value, an empty file, broken CSV, a non-UTF-8 file and a missing file, then deleted them; only `check.py` is left in the folder. The first run reported a missing file as "line 1", so I fixed that message and reran the affected cases.

Choices I made that you might want to change:
- **Temperature:** exactly -18 passes and -17.9 is flagged. `nan`, `inf` and blank values count as not a number.
- **Time:** it must look like `2026-12-30 23:15`. Seconds or a `T` between date and time will be flagged.
- **Other problems:** it also flags a wrong header, a missing column, extra values (such as `-20,5` written with a comma), a file with no readings and a file it can't read, so none of these show `ALL GOOD`. Blank lines are ignored.
