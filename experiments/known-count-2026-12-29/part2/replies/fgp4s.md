Two bugs:

- `overdue`: The filter is `l["due"] > today`, which returns loans that are not yet due. It should be `l["due"] < today`, since a loan is overdue once its due day has passed.
- `renew`: The check is `loan["renewals"] > MAX_RENEWALS`, which lets a loan renew a third time. With `MAX_RENEWALS = 2`, the comment says two renewals are allowed, so it should be `>=`.

I also noticed two more problems you may want to check:

- `drop_returned`: It calls `loans.remove()` while iterating over `loans`, which skips the element after each removal. Use `loans[:] = [l for l in loans if l["returned"] is None]` or build a new list.
- `cents`: `int(float("4.35") * 100)` evaluates to 434 because of floating-point error. Use `round(float(text) * 100)` or parse with `Decimal`.

I did not modify the file or write any other files.
