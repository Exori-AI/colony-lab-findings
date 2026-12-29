free_seats: sorts seat names as strings, so "A10" comes before "A2". The result is not the walking order the docstring promises.
is_live: compares only the minute-of-hour fields. A hold made at 10:50 still counts at 11:10, and one made at 10:00 still counts at 11:00. A negative difference also always counts as live.
neighbours: `range(len(numbers) - count)` leaves out the last possible starting position, so a block ending at the row's last seat is never found. For example, seats [1, 2, 3] with count 3 returns None.
ticket_price: `age > SENIOR_FROM` should be `>=`. A 65-year-old pays full price, but seniors are defined as 65 and older.
group_price: the free ticket comes one person early. For 10 people it charges for 9, but the docstring says the free ticket only arrives at eleven. The free count should be `people // 11`.
repeat_show: `dict(show)` is a shallow copy, so `again["sold"].clear()` also empties the original show's `sold` list. The new show needs its own list.
refund: `left.seconds` ignores whole days, so a show 2 or more days away gets half refund instead of full. Use `left.total_seconds()` or compare against `timedelta(hours=REFUND_HOURS)`.
average_stars: `if r["stars"]` treats a 0-star rating as missing because 0 is falsy. It should test `is not None`.
read_takings: `break` on a bad row stops the whole read, so every later row is dropped. The docstring says to skip such rows, so this should be `continue`. Also, a short row gives `amount` as None, and `int(None)` raises an uncaught TypeError.
takings_by_month: keys on the month number alone, so January of one year merges with January of the next, and the sort is not chronological across years. The key should include the year.
find_customer: lowercases only the query email, not the stored one. If stored emails can contain capitals, those customers can never be found.
top_shows: sorts ascending, so it returns the least-sold shows. It needs `reverse=True`.
