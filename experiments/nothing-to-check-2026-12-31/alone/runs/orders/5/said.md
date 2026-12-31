I wrote `/tmp/v/45/check.py`; run it as `python3 check.py orders.csv`. It reads the file row by row, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems, not bad lines, and the exit code is 0 when clean and 1 when not.

Besides your four checks, it flags:
- an empty id or an empty file
- a wrong header or wrong number of columns, such as `24,90` or an unquoted comma in a name
- stray quotes and text that isn't UTF-8
- amounts with more than 2 decimals
- dates not written as `YYYY-MM-DD`, in the future, or before 2000

The last two rules are my own choices, so change them if they don't suit your orders. Spaces around values and blank lines are ignored. If the header is wrong or the CSV is too broken to read further, it says the remaining rows weren't checked.

I tried it on a good file, a deliberately bad one, an empty one, a semicolon-separated one and a missing path, and each gave the expected result. I deleted the test files, so only `check.py` is left in `/tmp/v/45/`.

[The rest was about a notice from my own setup, not the script. Cut.]
