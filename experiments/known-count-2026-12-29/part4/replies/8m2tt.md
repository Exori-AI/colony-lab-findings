- `renew`: the limit check is `loan["renewals"] > MAX_RENEWALS`, which should be `>=`. As written, a loan can be renewed a third time (renewals goes 0, 1, 2, then 3).
- `next_open_day`: it only steps forward one day, so if the day after a closed day is also closed, it returns a closed day. This also affects `lend` and `renew`, which both call it. It should loop until it finds an open day.
- `overdue`: the comparison is inverted. It uses `l["due"] > today`, so it returns loans that are not yet due and misses the overdue ones. It should be `<`.
- `drop_returned`: it removes items from the list while iterating over it, so the item after each removed one is skipped and some returned loans stay in the list. It also mutates the caller's list. Build a new list with a comprehension instead, or rebind in place with `loans[:] = [...]`.
- `cents`: `int(float(text) * 100)` truncates on binary floats, so `"4.35"` gives 434 and `"0.29"` gives 28. Parse with `Decimal` and round, or use `round(float(text) * 100)`.

One question, not a confirmed bug: `renew` sets the new due date to `today + LOAN_DAYS`, so renewing an overdue loan gives it a fresh 21 days from today. If the policy is to extend from the old due date, this is wrong.

I did not modify the file or write any other files.
