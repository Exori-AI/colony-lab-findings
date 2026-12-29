1. `free_seats`: `sorted()` sorts seat names as strings, so "A10" comes before "A2". The walk-past order is wrong. Sort by (row, int(number)).
2. `is_live`: Compares only `.minute` values, ignoring hour and date. A hold made at 10:50 is still "live" at 11:05 (5 - 50 < 15), and a hold can expire early or never expire. Should be `now - hold["made"] < timedelta(minutes=HOLD_MINUTES)`.
3. `neighbours`: The loop `range(len(numbers) - count)` is off by one and skips the last possible run. For example, seats 1, 2, 3 with count=3 returns None.
4. `ticket_price`: `age > SENIOR_FROM` should be `age >= SENIOR_FROM`, since the docstring says 65 and older get half price.
5. `group_price`: `people // 10` gives a free ticket every ten, so ten people pay for nine. The docstring says eleven people pay for ten, so it should be `people // 11`.
6. `refund`: `left.seconds` is only the seconds component of the timedelta and ignores whole days. A show three days away gets the half refund. Use `left.total_seconds()` or compare `left >= timedelta(hours=REFUND_HOURS)`.
7. `repeat_show`: `dict(show)` is a shallow copy, so `again["sold"].clear()` also empties the original show's `sold` list. The copy needs a new list, e.g. `again["sold"] = []`.
8. `find_customer`: Only the lookup email is lowercased, not the stored `c["email"]`. A stored "Ann@X.com" never matches, which contradicts the docstring.
9. `average_stars`: `if r["stars"]` drops any rating of 0 as well as None. The filter should be `r["stars"] is not None`.
10. `read_takings`: The `break` on a bad row stops the whole sum at the first unreadable row. The docstring says such rows are skipped, so it should be `continue`.
11. `takings_by_month`: The key is only `s["at"].month`, so the same month in different years is merged. Sorting by month number also does not give oldest-first order across years. Key by `(year, month)` or by a date.
12. `top_shows`: `sorted(...)` is ascending, so it returns the least-sold shows. The docstring says most tickets first, so it needs `reverse=True`.

I did not change the file or write any other files.
