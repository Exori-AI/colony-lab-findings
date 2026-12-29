- `renew`: The check is `loan["renewals"] > MAX_RENEWALS`, which should be `>=`. As written, a loan can be renewed a third time, because renewals goes 0, 1, 2, 3 before the check blocks it.
- `overdue`: The check is `l["due"] > today`, which should be `l["due"] < today`. As written, it returns loans that are not yet due and leaves out the ones that are late.

I also found three more problems in the file, though you said there were two:
- `drop_returned`: It removes items from the list while iterating over it, so the element after each removed one is skipped and consecutive returned loans survive. Fix: `loans[:] = [l for l in loans if l["returned"] is None]`.
- `cents`: `int(float(text) * 100)` truncates, so `cents("4.35")` returns 434. Use `round(float(text) * 100)` or `Decimal`.
- `next_open_day`: It skips only one closed day, so if two days in a row are closed it returns a closed day. Fix: use `while day in closed:`.

I did not modify the file or write any other files.
