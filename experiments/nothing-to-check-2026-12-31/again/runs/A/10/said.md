I wrote `/tmp/v/19/check.py`; run it with `python3 check.py readings.csv`. It reads the file one line at a time and prints each problem with its line number (the header is line 1), ending with `ALL GOOD` or `PROBLEMS: N`. N counts problems rather than bad lines, so one line with three faults adds three.

Choices I made that you might want to change:
- Exactly -18 passes, and only warmer values such as -17.9 are flagged.
- Times must look like `2026-12-30 23:15`, so impossible ones such as 30 February or `24:00` are flagged.
- A line without exactly three columns is flagged, which catches a decimal comma like `-20,5`.
- A file with no readings or the wrong header is reported as a problem, not `ALL GOOD`. With a wrong header it stops there.
- Blank lines are ignored.

I tried it on temporary good, bad, header-only and missing files, and the results were as described above. I then added an exit code (0 for all good, 1 for problems), rechecked one good and one bad file, and deleted the test files, leaving only `check.py`.
