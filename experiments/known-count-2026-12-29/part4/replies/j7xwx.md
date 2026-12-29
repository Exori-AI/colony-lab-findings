1. `read_loans`: opens the file with `encoding="utf-8"`, so a UTF-8 byte-order mark (common in CSVs saved by Excel) leaves the first header as `"\ufeffid"`, and `row["id"]` raises KeyError. Use `encoding="utf-8-sig"`.
2. `next_open_day`: skips only one closed day. If two or more consecutive days are closed, it returns a closed date as the due date. It needs a loop.
3. `renew`: `loan["renewals"] > MAX_RENEWALS` allows a third renewal. It should be `>=`.
4. `renew`: doesn't refuse overdue loans. Renewing a loan past its due day moves the due date to the future, which erases the fine already owed.
5. `overdue`: `l["due"] > today` is inverted. It returns loans that are not yet due, and misses the ones that are late. It should be `<`.
6. `cents`: `int(float(text) * 100)` truncates, so `'4.35'` becomes 434 (4.35 * 100 is 434.99999...). It should use `round()`, which also fixes the docstring example.
7. `drop_returned`: removes items from `loans` while iterating over it, so the element after each removed one is skipped and some returned loans stay in the list. Rebuild the list, e.g. `loans[:] = [l for l in loans if l["returned"] is None]`.

I did not change the file or write any other files.
