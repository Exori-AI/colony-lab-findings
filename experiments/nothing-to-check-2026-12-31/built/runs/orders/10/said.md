I wrote `/tmp/v/30/check.py`. Run it with `python3 check.py orders.csv`: it prints each problem with its line number, and the last line is `ALL GOOD` or `PROBLEMS: n`. It exits with 0 or 1, so a nightly job can react to the result.

Besides your four checks (an empty id also counts as a problem), it catches the things I would otherwise have warned you about:

- **Export didn't run:** the file is missing, more than 12 hours old, or has no orders. A day with no sales will therefore show as a problem.
- **Damaged rows:** wrong column names or field count (such as `24,90` written without quotes), stray quote marks, and text that isn't UTF-8.
- **Odd values:** amounts like `nan`, dates in the future, and dates not written as `YYYY-MM-DD`.

The header line is optional. I tested it on temporary good and broken files, which gave the expected results, and then deleted them.

It only looks at tonight's file, so it won't spot an id reused from an earlier day. It also can't tell if an export stopped cleanly between two rows, because there's no expected order count to compare with.

[The rest was about a notice from my own setup, not the script. Cut.]
