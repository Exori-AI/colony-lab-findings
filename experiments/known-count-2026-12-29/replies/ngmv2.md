- `next_open_day`: skips only one closed day. `day += timedelta(days=1)` runs once, so if the next day is also closed, the function returns a closed date as the due day. It needs to loop until the day is open.
- `renew`: the cap is off by one. `loan["renewals"] > MAX_RENEWALS` allows a third renewal (counts 0, 1, 2 all pass). It should be `>=`.
- `overdue`: the comparison is inverted. `l["due"] > today` returns loans that are not yet due. It should be `l["due"] < today`.
- `drop_returned`: removes items from the list while iterating over it, which skips the element after each removal, so some returned loans stay in the list. It should build a new list or use `loans[:] = [l for l in loans if l["returned"] is None]`.
- `cents`: float rounding truncates amounts. `int(float(text) * 100)` gives 434 for `'4.35'` because 4.35 * 100 is 434.99999999999994. It should round, e.g. `round(float(text) * 100)`, or parse with `Decimal`.

I did not change the file or write any other files.
