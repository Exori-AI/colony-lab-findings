I wrote `/tmp/w/6/check.py`; run it as `python3 check.py orders.csv`. I tried it on temporary files, both good and deliberately broken, then deleted them; the problems I planted were reported, and the clean file gave `ALL GOOD`.

It reads the file row by row and prints each problem with its line number (the header is line 1). The last line is `ALL GOOD` or `PROBLEMS: N`, where N counts problems, so one bad row can add several. It also exits with 0 when all is good and 1 otherwise, in case your nightly job should react to that.

So that a failed export doesn't pass as fine, I also made these count as problems: a missing or empty file, wrong column names, a header with no orders, a row with the wrong number of values, an empty id, and text that isn't UTF-8. If you can have days with no orders, remove the `orders == 0` check near the end of `find_problems`.

Amounts must be plain numbers with a dot, such as `24.90`, so `€24.90` or `1e3` are flagged. Dates must be written as `YYYY-MM-DD`.

It does **not** check that the dates are today's. If an export fails and leaves yesterday's file in place, it will still say `ALL GOOD`. If each export should contain only that day's orders, I can add that check; it depends on whether the job can run after midnight.
