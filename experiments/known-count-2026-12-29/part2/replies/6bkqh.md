- `renew`: The check is `loan["renewals"] > MAX_RENEWALS`, which should be `>=`. As written, a loan can be renewed a third time.
- `overdue`: The filter is `l["due"] > today`, which should be `<`. It returns loans that are not yet due and leaves out the overdue ones.
- `drop_returned`: Calling `loans.remove()` while iterating over `loans` skips the element after each removed one, so consecutive returned loans survive. Build a new list or filter with a comprehension instead.
- `next_open_day`: It moves forward only one day. If that day is also in `closed`, the due date lands on a closed day. This affects `lend` and `renew`. It needs a loop (`while day in closed`).
- `cents`: `int(float(text) * 100)` truncates, so `"4.35"` becomes 434 because 4.35 * 100 is 434.99999999999994 in floating point. Parse with `Decimal` and round to whole cents.

Not clearly a bug, but worth confirming: `renew` sets the new due date from today rather than from the loan's current due date.
