free_seats: `sorted()` on strings puts A10 to A14 before A2, so the result is not in walking order. Sort by (row, number).
is_live: It compares only `.minute` fields, so holds that cross an hour boundary are wrong (a hold made at 10:50 is still live at 11:05). Use `now - hold["made"] < timedelta(minutes=HOLD_MINUTES)`.
neighbours: `range(len(numbers) - count)` skips the last possible window. It should be `len(numbers) - count + 1`, since three free seats A1 to A3 with count=3 returns None.
ticket_price: `age > SENIOR_FROM` charges full price at exactly 65. The docstring says 65 and older pay half, so it should be `>=`.
group_price: `people // 10` gives 9 paid for 10 people. The rule is one free per ten paid, so it should be `people // 11`.
refund: `timedelta.seconds` ignores whole days, so a sale 3 days before the show gets half price. Compare `left` with `timedelta(hours=REFUND_HOURS)` or use `total_seconds()`.
repeat_show: `dict(show)` is a shallow copy, so `again["sold"]` is the same list and `.clear()` empties the original show's sold list too. Give the copy its own list.
find_customer: The stored email is compared as-is against the lowercased input, so a stored address with capitals never matches. Lowercase `c["email"]` as well.
average_stars: `if r["stars"]` drops 0-star ratings, which the docstring counts (0 to 5). It should test `is not None`.
read_takings: `break` on an unreadable amount stops the whole file, so later rows are lost. The docstring says to skip such rows, so use `continue`.
takings_by_month: The key is only `s["at"].month`, so the same month in different years is merged. Key by `(year, month)`.
top_shows: `sorted` is ascending, so it returns the least-sold shows. It needs `reverse=True`.
