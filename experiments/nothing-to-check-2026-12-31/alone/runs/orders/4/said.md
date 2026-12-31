I wrote `/tmp/v/44/check.py`; run it with `python3 check.py orders.csv`. I tried it on throwaway files (good, broken, empty, header only, no header, missing) and then deleted them, so only the script is left in the folder.

It reads the file one order at a time and prints each problem with its line number, remembering ids so that a repeat points back to the first one. The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems rather than bad lines, so one line can add several. The exit code is 0 when all is good and 1 otherwise.

Besides your four checks, it also flags:

- **File problems:** a wrong or missing header, an empty file or one with no orders, a file it can't open, and characters that aren't UTF-8.
- **Broken rows:** an empty id, the wrong number of columns (such as an unquoted `24,90`), and stray quotes.
- **Suspicious values:** `nan` or `inf` as an amount, more than 2 decimals (`1.000` may have meant a thousand), dates not written as `YYYY-MM-DD`, and dates in the future.

A wrong header stops the check before any rows are read, and a quote that is never closed stops it at that point, so fix those and run it again. The future-date check was my own call: it compares against your computer's date, so if you take post-dated orders, delete the two lines under `if parsed > today`.

[The rest was about a notice from my own setup, not the script. Cut.]
