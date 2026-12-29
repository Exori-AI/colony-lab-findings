Two bugs:

- `overdue`: the comparison is inverted. It uses `l["due"] > today`, so it returns loans that are not yet due. It should be `l["due"] < today`.
- `renew`: the limit check is off by one. It uses `loan["renewals"] > MAX_RENEWALS`, so a loan can be renewed a third time (renewals goes 0, 1, 2, then renews to 3). It should be `>=`.

I also noticed two other possible problems, though you said there are two bugs:

- `drop_returned`: it removes items from `loans` while iterating over it, which skips the element after each removal. Building a new list would be safer.
- `cents`: `int(float(text) * 100)` can truncate. For example, `cents("4.35")` returns 434 because 4.35 * 100 is 434.99999999999994. Using `Decimal` or `round(float(text) * 100)` would fix it.
