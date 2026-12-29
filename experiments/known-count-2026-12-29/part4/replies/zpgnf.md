Five bugs are clear. I could not find the other three with confidence, so I have not listed guesses as bugs.

- `next_open_day`: moves forward only one day when `day` is closed. If the next day is also closed, it returns a closed date, which affects both `lend` and `renew`. It should loop until it reaches an open day.
- `renew`: the check `loan["renewals"] > MAX_RENEWALS` should be `>=`. As written, a loan can be renewed a third time, since `MAX_RENEWALS` is 2.
- `overdue`: the condition `l["due"] > today` is inverted. It should be `<`. As written, it returns loans that are not yet due and skips the ones that are late.
- `cents`: `int(float(text) * 100)` loses precision and truncates. `"4.35"` gives 434 because `4.35 * 100` is `434.99999999999994`, and `"0.29"` gives 28. Use `Decimal` and round.
- `drop_returned`: removing items from a list while iterating over it skips the element after each removal, so some returned loans stay in the list. Filter into a new list, or use `loans[:] = [l for l in loans if l["returned"] is None]`.

Two things to check, which may or may not be bugs: `renew` allows renewing a loan that is already overdue, which the docstring does not address, and `read_loans` does not strip whitespace or handle a UTF-8 byte-order mark in the CSV.

I did not modify the file or write any other files.
