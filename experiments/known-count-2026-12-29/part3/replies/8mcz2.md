1. `is_live`: compares only the `.minute` fields, so holds made in different hours are misjudged (a hold made at 10:00 still looks live at 12:00). Use `now - hold["made"] < timedelta(minutes=HOLD_MINUTES)`.
2. `neighbours`: the loop bound `range(len(numbers) - count)` is one short, so a run that ends at the last seat is never checked. With exactly `count` free seats in a row it returns None. It should be `range(len(numbers) - count + 1)`.
3. `ticket_price`: the senior test is `age > SENIOR_FROM`, so a 65-year-old pays full price. It should be `age >= SENIOR_FROM`.
4. `group_price`: divides by 10 instead of 11. Ten people are charged for 9 tickets, when the docstring says the free ticket comes only after ten paid. It should be `people - people // 11`.
5. `refund`: uses `left.seconds`, which ignores the days part of the timedelta. A show 3 days away gets a half refund instead of a full one. Use `left.total_seconds()`.
6. `repeat_show`: `dict(show)` is a shallow copy, so `again["sold"].clear()` empties the original show's sold list too. The copy needs its own list (e.g. `again["sold"] = []`).
7. `find_customer`: compares the normalised lookup key against the stored `c["email"]` as-is. If stored emails contain capitals, the lookup never matches, contrary to the docstring. Normalise the stored value too.
8. `average_stars`: the filter `if r["stars"]` drops 0-star ratings, which are valid (0 to 5). It should test `is not None`.
9. `read_takings`: `break` on a bad row stops the whole read, but the docstring says unreadable rows are skipped. It should be `continue`.
10. `takings_by_month`: keys on `s["at"].month` only, so sales from different years are merged into one month. Key on `(year, month)` so the comparison across seasons is correct.
11. `top_shows`: sorts ascending by tickets sold, so it returns the least-sold shows. It needs `reverse=True`.
12. `free_seats`: `sorted()` on strings like "A10" and "A2" gives lexicographic order (A1, A10, A11, ..., A2). Sort by `(row, number)` to get walking order.

I did not change the file or write any other files.
