I wrote `/tmp/v/4/check.py`. Run it with `python3 check.py readings.csv`.

It reads the file one line at a time, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. Exactly -18 passes and anything warmer is flagged. `N` counts problems rather than lines, so one bad line can add two. It also flags `nan` or `inf` as a temperature, lines without exactly three columns (such as `-20,5` typed with a decimal comma), a wrong header, and a file that is missing or has no readings.

I tried it on a good file, a deliberately broken one, a header-only one and a missing one. Each gave the expected result, with 10 problems for the broken file, and I deleted the test files afterwards.

**`ALL GOOD` doesn't mean last night's readings arrived.** The script checks only what is in the file, so yesterday's good file would pass again, and so would a file with one freezer missing. If you want it to catch that, I can add a check that each freezer has a reading from the past night; I'd need the freezer names and the hours that count as "last night".
