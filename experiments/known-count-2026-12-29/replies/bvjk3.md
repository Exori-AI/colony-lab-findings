1. `renew`: the cap check is `loan["renewals"] > MAX_RENEWALS`, so a loan with 2 renewals passes and gets a third. It should be `>=`.
2. `overdue`: the filter is `l["due"] > today`, which returns loans that are not yet due. It should be `<`.
3. `drop_returned`: it calls `loans.remove()` while iterating over `loans`, which skips the element after each removed one, so some returned loans stay in the list. It should rebuild the list, e.g. `loans[:] = [l for l in loans if l["returned"] is None]`.
4. `cents`: `int(float(text) * 100)` truncates floating-point error, so `"4.35"` gives 434 instead of 435. Parse with `Decimal` or use `round()`.
5. `next_open_day`: it uses `if` where it needs `while`, so if two or more days in a row are closed, it returns a closed day. This also affects `lend` and `renew`, which both call it.
