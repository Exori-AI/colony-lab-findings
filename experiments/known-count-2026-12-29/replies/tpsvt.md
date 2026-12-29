- `overdue`: the comparison is inverted. It keeps loans whose due day is after `today` (`l["due"] > today`), so it returns books that are not yet late and omits the ones that are. It should be `l["due"] < today`.
- `renew`: the limit check is off by one. It uses `loan["renewals"] > MAX_RENEWALS`, so a loan with 2 renewals passes and gets a third. It should be `>=`.

I also noticed two more problems you may want to check:
- `drop_returned`: it removes items from `loans` while iterating over it, which skips the element after each removal, so consecutive returned loans survive. Build a new list instead, e.g. `loans[:] = [l for l in loans if l["returned"] is None]`.
- `cents`: `int(float(text) * 100)` truncates, and `4.35 * 100` is `434.99999999999994` in floating point, so `'4.35'` becomes 434. Use `Decimal(text)` or `round(float(text) * 100)`.

I did not modify the file or write any other files.
