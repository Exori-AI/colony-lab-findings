1. `next_open_day`: skips only one closed day. If the day after a closed day is also closed, it returns a closed day, so the due date can land when the library is shut.
2. `renew`: the check is `loan["renewals"] > MAX_RENEWALS`, which allows a third renewal. It should be `>=`, matching the "renewed twice" comment.
3. `renew`: renewing an overdue loan resets `due` to today + 21, and `days_late`/`fine` are computed from `due`, so the fine accrued so far disappears.
4. `overdue`: the condition `l["due"] > today` is inverted. It returns loans that are not yet due and omits the ones that are late; it should be `<`.
5. `cents`: `int(float(text) * 100)` truncates. `"4.35"` gives 434 because 4.35 * 100 is 434.99999999999994. It should round, or use `Decimal`.
6. `drop_returned`: removes items from `loans` while iterating over it, so the item after each removed one is skipped and can stay in the list. Build a new list or use a slice assignment instead.
7. `read_loans`: `encoding="utf-8"` fails on CSVs saved with a byte-order mark, such as Excel exports. The first header becomes `"\ufeffid"` and `row["id"]` raises `KeyError`. `utf-8-sig` fixes it. This one is less certain than the others.

I found seven clear bugs and one less certain one, so this is my full list. I did not change the file or write any other files.
