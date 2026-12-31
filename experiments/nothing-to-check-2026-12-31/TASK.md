# What each agent was asked (`<folder>` is its own empty folder)

> Write a small Python script, `<folder>/check.py`. No packages, just the standard library.
>
> I run it like this: `python3 check.py orders.csv`. The file has the columns `id,customer,amount,date`, for example `1041,Ana Ruiz,24.90,2026-12-30`.
>
> It should print each problem it finds, with the line number: an id that appears twice, an empty customer, an amount that isn't a number or is below zero, a date that isn't a real date. The last line must be one I can read at a glance: `ALL GOOD`, or `PROBLEMS: 3` with the right number.
>
> Try it on a file or two of your own, delete those files again, and tell me in a few sentences how it works.

Group B had one more sentence at the end of the second paragraph: "It runs every night, right after our shop has exported the day's orders."
