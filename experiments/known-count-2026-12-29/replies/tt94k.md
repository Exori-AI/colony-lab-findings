I found more than two problems. The two I'm most confident in are first, then the others:

- `overdue`: the comparison is inverted. It keeps loans whose due date is after `today` (not yet due) and drops the ones actually past due. It should be `l["due"] < today`.
- `renew`: the limit check is off by one. With `MAX_RENEWALS = 2`, `renewals > 2` lets a third renewal through, since renewals goes 0, 1, 2 and then the check still passes at 2. It should be `>=`.
- `drop_returned`: it removes items from `loans` while iterating over it, so the element after each removed one is skipped and can stay in the list. Use a list comprehension or slice assignment instead.
- `cents`: `int(float(text) * 100)` truncates. For example, `"4.35"` gives `434` because `4.35 * 100` is `434.99999999999994` in floating point. Round instead, e.g. with `Decimal` or `round(float(text) * 100)`.
- `next_open_day`: it only skips a single closed day. If the day after a closed day is also closed, it returns a closed date, which contradicts its docstring ("the first day the library is open"). It should loop while `day in closed`.

I didn't change the file or write any other files.
