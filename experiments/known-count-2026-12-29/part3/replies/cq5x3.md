free_seats (line 25): `sorted` on strings puts seats in alphabetical order (A1, A10, A11, ... A2), not the walking order the docstring promises.
is_live (line 30): compares only the minute-of-hour, so holds expire wrongly across hour boundaries. A hold made at 10:50 still counts at 11:10, and a hold made at 10:00 still counts at 11:05. Use `now - hold["made"] < timedelta(minutes=HOLD_MINUTES)`.
neighbours (line 44): `range(len(numbers) - count)` should be `range(len(numbers) - count + 1)`. It misses a run that ends at the row's last free seat, so a row with only seats 1-3 free and count=3 returns None.
ticket_price (line 52): `age > SENIOR_FROM` should be `>=`, since 65-year-olds should pay half.
group_price (line 59): `people // 10` should be `people // 11` for "one free for every eleven". As written, a group of ten pays for nine.
refund (line 81): `left.seconds` ignores the days part of the timedelta, so a show three days away gets half refund. Compare the whole timedelta: `left >= timedelta(hours=REFUND_HOURS)`.
repeat_show (line 88): `dict(show)` is a shallow copy, so `again["sold"]` is the same list and `.clear()` wipes the original show's sales too. Copy the list.
find_customer (line 104): only the query is lowercased. Stored emails with capitals never match. Normalize `c["email"]` as well.
average_stars (line 111): `if r["stars"]` drops 0-star ratings because 0 is falsy. Test `is not None`.
read_takings (line 123): `break` stops reading at the first bad row, so every later row is dropped. The docstring says bad rows are skipped, so this should be `continue`. Also, a short row gives `None` for `amount`, and `int(None)` raises an uncaught TypeError.
takings_by_month (line 132): keys on month number only, so January 2026 and January 2027 are merged. Sorting by month number also isn't "oldest first" across years. Key by (year, month).
top_shows (line 148): sorts ascending, so it returns the least-sold shows. It needs `reverse=True`.
fill_rate (line 143): `round()` uses banker's rounding, so an exact .5 goes to the even number. 14 seats of 112 gives 12%, not 13%.
split_bill (line 64): minor. `people == 0` raises ZeroDivisionError.
