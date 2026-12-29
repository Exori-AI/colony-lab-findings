- `free_seats`: sorts seat names as strings, so A10 to A14 come before A2. Sort by row, then by the numeric seat number.
- `is_live`: compares only the `.minute` fields, not elapsed time. A hold made at 10:50 still counts at 11:02, and a hold made at 10:00 counts again at 11:00. Use `now - hold["made"] < timedelta(minutes=HOLD_MINUTES)`.
- `neighbours`: `range(len(numbers) - count)` should be `range(len(numbers) - count + 1)`. It misses runs that end at the last seat of a row, so seats 12-14 free with `count=3` returns None.
- `ticket_price`: `age > SENIOR_FROM` should be `>=`, since 65 and older should pay half. A 65-year-old currently pays full price.
- `group_price`: uses `people // 10`, but one free ticket per ten paid means one free per eleven people (`people // 11`). Ten people are charged for nine tickets.
- `sell`: has no holds argument, so it can sell a seat another customer currently holds. It also accepts any string as a seat, without checking it exists in the hall.
- `refund`: `left.seconds` ignores the days part of the timedelta. A show three days away has `seconds == 0`, so it gets half instead of a full refund. Compare `left >= timedelta(hours=REFUND_HOURS)` instead.
- `repeat_show`: `dict(show)` is a shallow copy, so `again["sold"]` is the same list as `show["sold"]`. `.clear()` empties the original show's sales too. Use `again["sold"] = []`.
- `find_customer`: normalizes the input email but compares it against the stored `c["email"]` unnormalized, so a stored address with capitals is never found.
- `average_stars`: `if r["stars"]` drops 0-star ratings, which the docstring says are valid. Only None should be excluded, so use `is not None`.
- `read_takings`: `break` on a bad row stops reading the rest of the file, but the docstring says bad rows are skipped. Use `continue`. A row with a missing `amount` (None) also raises an uncaught TypeError.
- `takings_by_month`: keys on `.month` alone, so January 2025 and January 2026 are summed together. The sort is by month number, so a season from September to April lists January to April first, not oldest first. Key by `(year, month)`.
- `top_shows`: sorts ascending, so it returns the least-sold shows. It needs `reverse=True`.
- `fill_rate`: `round()` uses round-half-to-even, so 12.5% becomes 12. This is minor but may not match "whole per cent" as intended.
- `split_bill`: `people == 0` raises ZeroDivisionError. This is a minor edge case.

I only read the file and did not run it.
