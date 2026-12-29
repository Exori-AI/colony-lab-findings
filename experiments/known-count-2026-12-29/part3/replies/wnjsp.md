1. free_seats: sorts seat names as strings, so "A10" and "A11" come before "A2". The walk order is wrong. Sort by row letter, then by the numeric part.
2. is_live: compares only the `.minute` fields, ignoring hour and date. A hold made at 10:50 checked at 11:05 gives 5 - 50 = -45, which counts as live. Use `now - hold["made"] < timedelta(minutes=HOLD_MINUTES)`.
3. neighbours: `range(len(numbers) - count)` stops one window short, so a run of `count` seats ending at the highest seat number in a row is never found. Use `len(numbers) - count + 1`.
4. ticket_price: `age > SENIOR_FROM` should be `age >= SENIOR_FROM`, since the docstring says 65 and older. A 65-year-old pays full price.
5. group_price: `people // 10` makes 10 people pay for 9. The docstring says the free ticket comes with the eleventh person, so it should be `people // 11`.
6. refund: `left.seconds` ignores whole days, so a show three days away has `seconds` near 0 and gets half price. Use `left.total_seconds() >= REFUND_HOURS * 3600`.
7. repeat_show: `dict(show)` is a shallow copy, so `again["sold"].clear()` also empties the original show's sold list. Give the copy its own list, e.g. `again["sold"] = []`.
8. find_customer: lowercases the input but compares it to `c["email"]` as stored, so a customer whose stored address has capitals is never found. Normalize the stored address too. This is a bug only if stored emails aren't already normalized, which I can't check from this file alone.
9. average_stars: `if r["stars"]` treats a 0-star rating as missing, because 0 is falsy. The docstring says only None should be excluded, so use `r["stars"] is not None`.
10. read_takings: `break` on an unreadable row stops the whole read, so every later row is dropped. The docstring says to skip such rows, so use `continue`.
11. takings_by_month: keys only on `s["at"].month`, so the same month in different years is merged. The result is also ordered by month number, not by date. Key on `(s["at"].year, s["at"].month)`.
12. top_shows: sorts ascending by tickets sold, so it returns the least-sold shows. It needs `reverse=True`.
