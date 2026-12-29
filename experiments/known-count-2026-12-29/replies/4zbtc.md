- `next_open_day`: steps forward only one day, so if the next day is also closed (a holiday weekend, say) it returns a closed date. Use `while day in closed:` instead. `lend` and `renew` inherit this because both call it.
- `renew`: `loan["renewals"] > MAX_RENEWALS` should be `>=`. As written, a loan can be renewed three times, not two (renewals go 0, 1, 2, 3).
- `overdue`: `l["due"] > today` is inverted. It returns loans that are not yet due. It should be `l["due"] < today`.
- `cents`: `int(float(text) * 100)` truncates after float multiplication. `cents("4.35")` gives 434 because 4.35 * 100 is 434.99999999999994. Use `Decimal` and round.
- `drop_returned`: removing items from a list while iterating over it skips the element after each removed one, so consecutive returned loans survive. Use `loans[:] = [l for l in loans if l["returned"] is None]`.
- `renew` (needs confirmation, possibly policy rather than bug): the new due date is counted from `today`, not from the old due date, so renewing early gives back the unused days. It also doesn't reject overdue loans. Check whether that is intended.

I only read the file and did not run it or any tests.
