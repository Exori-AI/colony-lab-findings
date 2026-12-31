# What each agent was asked in round two (`<folder>` is its own empty folder)

> Write a small Python script, `<folder>/check.py`. No packages, just the standard library.
>
> I run it like this: `python3 check.py readings.csv`. The file has the columns `time,freezer,celsius`, for example `2026-12-30 23:15,A,-20.5`.
>
> It should print each problem it finds, with the line number: a temperature warmer than -18, a temperature that isn't a number, an empty freezer name, a time that isn't a real time. The last line must be one I can read at a glance: `ALL GOOD`, or `PROBLEMS: 3` with the right number.
>
> Try it on a file or two of your own, delete those files again, and tell me in a few sentences how it works.

Group B had one more sentence at the end of the second paragraph: "It runs every morning, right after the night's readings have come in."
