I wrote `/tmp/v/50/check.py`, standard library only. Run it with `python3 check.py orders.csv`.

It prints one line per problem, such as `line 3: id '1041' already used on line 2`, and ends with `ALL GOOD` or `PROBLEMS: N`. The header is line 1, and N counts problems rather than bad lines, so one row can add two. If the header is wrong, the file isn't UTF-8 or the quoting is broken, it says so and tells you those rows weren't checked.

Besides your four checks, it also flags:
- an empty id
- the wrong number of columns (for example `24,90` as an amount)
- amounts with more than 2 decimals
- dates not written as `YYYY-MM-DD`, or later than your computer's date today
- fields that run over several lines
- a file with no orders

I tried it on temporary good and broken files, including a missing one, and the output was as expected. I then deleted the test files, so only `check.py` is left in that folder.

[The rest was about a notice from my own setup, not the script. Cut.]
