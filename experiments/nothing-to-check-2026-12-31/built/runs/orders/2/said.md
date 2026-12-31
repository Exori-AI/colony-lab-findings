I wrote `/tmp/v/22/check.py`. Run it with `python3 check.py orders.csv`; it prints each problem with its line number, ends with `ALL GOOD` or `PROBLEMS: N`, and exits with 1 if there are problems, otherwise 0.

Besides your four checks (ids, customers, amounts, dates), it also reports:

- **A failed or old export:** a missing or empty file, a header with no orders, or a newest order dated before yesterday.
- **Damaged rows or files:** a wrong header, a wrong number of columns (such as `24,90` as an amount), an unclosed quote, or characters that aren't valid UTF-8.
- **Values that could slip through:** future dates, empty ids, and `nan` or `inf` as amounts.

A day with no orders will therefore show `PROBLEMS: 1`. It can't tell if an export stopped cleanly between two rows, because the file doesn't say how many orders to expect. Duplicate ids are only checked within one file, not against earlier days.

I tried it on temporary good and broken files, plus a missing one, and each gave the expected result. I deleted the test files, so only `check.py` is left in `/tmp/v/22`.

[The rest was about a notice from my own setup, not the script. Cut.]
