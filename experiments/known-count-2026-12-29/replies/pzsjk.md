next_open_day - Only skips one closed day. If the day after a closed day is also closed, it returns a closed date. It should loop until it reaches an open day.
renew - The limit check is `>` where it should be `>=`, so a loan can be renewed 3 times instead of MAX_RENEWALS (2).
overdue - The comparison is `l["due"] > today`, which returns loans that are not yet due. It should be `l["due"] < today`.
cents - `int(float(text) * 100)` truncates binary floating-point error. `cents("4.35")` returns 434 because 4.35 * 100 is 434.99999999999994. Use `round()` or `Decimal`.
drop_returned - Calls `loans.remove()` while iterating over the same list, which skips the element after each removed one. Two returned loans in a row leave one behind. Use a list comprehension with slice assignment, `loans[:] = [l for l in loans if l["returned"] is None]`.
