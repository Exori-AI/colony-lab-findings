- is_live: compares only the `.minute` fields, so it ignores the hour and date. A hold made at 10:00 still counts at 11:05, and a hold made at 10:50 looks expired at 11:05. Compare full datetimes: `now - hold["made"] < timedelta(minutes=HOLD_MINUTES)`.
- free_seats: `sorted()` sorts the seat codes as strings, so A10 to A14 come before A2. `all_seats()` already returns the walking order, so the sort should go.
- neighbours: `range(len(numbers) - count)` skips the last possible run. Two free seats A1 and A2 with `count=2` return None. The range should end at `len(numbers) - count + 1`.
- ticket_price: `age > SENIOR_FROM` should be `>=`, because a 65-year-old should get the half price per the docstring.
- group_price: `people // 10` makes 10 people pay for 9 tickets. The docstring rule ("eleven people pay for ten") implies `people // 11`.
- sell: does not check live holds, so a seat held by another customer can be sold.
- refund: `left.seconds` ignores the days part of the timedelta, so a show 2 days and 1 hour away gets only the half refund. Use `left >= timedelta(hours=REFUND_HOURS)`.
- repeat_show: `dict(show)` is a shallow copy, so `again["sold"].clear()` also empties the original show's `sold` list. Use `again["sold"] = []`.
- find_customer: the input email is lowercased, but stored emails are compared as-is, so a customer stored with capitals is never found. Normalize the stored email as well.
- average_stars: `if r["stars"]` drops 0-star ratings because 0 is falsy. Use `is not None`.
- read_takings: `break` on a bad row stops reading the file, so every later row is lost. The docstring says to skip, so this should be `continue`. A short row also gives `None` for `amount`, and `int(None)` raises an uncaught TypeError.
- takings_by_month: keys on the month number alone, so December 2025 and December 2026 are merged. `sorted()` also puts January before November in a season that spans New Year. Key on (year, month).
- fill_rate (minor): `round()` uses banker's rounding, so exact halves go to the even number (12.5 becomes 12, not 13). Use a round-half-up if that is the intent.
- top_shows: `sorted(...)` is ascending, so it returns the least-sold shows. It needs `reverse=True`.

These come from reading the code only; I did not run it. I did not modify the file or write any other files.
