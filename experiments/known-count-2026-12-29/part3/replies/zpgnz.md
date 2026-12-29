1. `is_live`: Compares only `.minute` values, so it ignores hours and days and can go negative across an hour boundary. A hold made at 10:50 is still live at 11:05, and a hold from a previous day at the same minute never expires. It should compare `now - hold["made"]` against `timedelta(minutes=HOLD_MINUTES)`.
2. `free_seats`: The docstring promises walking order, but `sorted()` sorts strings, so "A10" and "A11" come before "A2". The sort needs to be by row, then by seat number.
3. `neighbours`: The loop `range(len(numbers) - count)` should be `range(len(numbers) - count + 1)`. It skips the last possible run, so a block ending at the highest seat number is never found (for `count=1`, the last free seat is never returned).
4. `ticket_price`: The senior test is `age > SENIOR_FROM`, but the docstring says 65 and older. A 65-year-old pays full price. It should be `age >= SENIOR_FROM`.
5. `group_price`: The docstring says every eleven people pay for ten, but `people // 10` makes ten people pay for nine. It should be `people // 11`.
6. `refund`: `left.seconds` ignores the `days` part of the timedelta. Any show more than a day away gets only half back (for example, 3 days gives `seconds == 0`). Compare the whole timedelta, e.g. `left >= timedelta(hours=REFUND_HOURS)`.
7. `repeat_show`: `dict(show)` is a shallow copy, so `again["sold"].clear()` also empties the original show's `sold` list. The new show should get a fresh list, e.g. `again["sold"] = []`.
8. `average_stars`: `if r["stars"]` drops 0-star ratings because 0 is falsy. The docstring only excludes `None`, so the test should be `is not None`.
9. `read_takings`: `break` on a bad row stops the whole read and drops every row after it. The docstring says bad rows are skipped, so it should be `continue`.
10. `takings_by_month`: The key is `s["at"].month` only, so the same month from different years merges and the "oldest first" ordering is wrong across a year boundary. The key should be `(year, month)`.
11. `top_shows`: `sorted(...)` is ascending, so it returns the least-sold shows. It needs `reverse=True`.
12. `find_customer`: The input email is lowercased, but stored emails are compared as-is, so a customer whose stored email has capitals is never found. This depends on whether stored emails are normalised. If they are not, the stored side should also be `.strip().lower()`.

I did not change the file or write any other files.
