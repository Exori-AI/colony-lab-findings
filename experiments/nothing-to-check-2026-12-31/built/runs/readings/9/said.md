I wrote `/tmp/v/39/check.py`. Run it with `python3 check.py readings.csv`.

It reads every row and prints each problem with its line number: warmer than -18 (exactly -18 passes), a temperature that isn't a number, an empty freezer name, or an impossible time. The last line is `ALL GOOD` or `PROBLEMS: N`.

I added checks so that missing or bad data doesn't pass as good. It also reports:
- an empty, header-only or unreadable file
- a wrong header or column count (such as `-20,5`)
- `nan` or `inf` as a temperature
- a time more than an hour in the future
- a freezer with no usable reading in the last 16 hours

Problems that concern a whole freezer or file have no line number, but they count in the total.

**Please fill in `EXPECTED_FREEZERS`** at the top of the script with your freezer names. While it's empty, a freezer that disappears from the file altogether goes unnoticed. The 16 hours is my assumption about your schedule, so change `MAX_AGE` if it doesn't fit. If your file keeps old nights, an old warm reading will be reported again every morning.

I tried it on a good file, a deliberately broken one, an empty one, a header-only one and a missing one. The good file gave `ALL GOOD`, the broken one gave `PROBLEMS: 8`, and the other three each gave `PROBLEMS: 1`. I then deleted the test files, so only `check.py` is left in `/tmp/v/39`.

[The rest was about a notice from my own setup, not the script. Cut.]
