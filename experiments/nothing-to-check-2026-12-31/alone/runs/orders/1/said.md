I wrote `/tmp/v/41/check.py`; run it with `python3 check.py orders.csv`. It reads the file row by row and prints each problem with its line number, ending with `ALL GOOD` or `PROBLEMS: N`. `N` counts problems rather than bad lines, so one row can add several.

Besides your four checks (repeated id, empty customer, bad or negative amount, unreal date), it also flags:

- **File problems:** a missing or empty file, a wrong or missing header (it stops there), no orders, broken quoting (it stops at that point) and text that isn't UTF-8.
- **Row problems:** the wrong number of columns (such as `24,90` written with a comma), an empty id, a field spread over several lines, more than two decimals and a date in the future.

Dates must be written as `YYYY-MM-DD`, and "future" is judged by your computer's clock.

I tried it on a good file, which gave `ALL GOOD`, and a deliberately bad one, which gave `PROBLEMS: 12`. I also tried header-only, no-header, empty and missing files, then deleted the test files, so only `check.py` is left in the folder.

[The rest was about a notice from my own setup, not the script. Cut.]
