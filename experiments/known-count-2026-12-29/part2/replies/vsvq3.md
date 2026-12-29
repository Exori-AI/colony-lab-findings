I found six bugs. I did not modify the file.

- `renew`: The check is `loan["renewals"] > MAX_RENEWALS`, which allows three renewals (counts 0, 1 and 2 all pass), not the two the comment promises. It should be `>=`.
- `overdue`: The test is `l["due"] > today`, so it returns loans that are not yet due and misses the overdue ones. It should be `l["due"] < today`.
- `drop_returned`: It calls `loans.remove()` while iterating over the same list, which skips the element after each removal. Two returned loans in a row leave the second one behind. Build a new list instead, e.g. `loans[:] = [l for l in loans if l["returned"] is None]`.
- `cents`: `int(float(text) * 100)` truncates binary floats. `cents("0.29")` returns 28 because `0.29 * 100` is `28.999999999999996`. Use `Decimal` or `round()` before `int()`.
- `next_open_day`: It advances only one day. If the day after a closed day is also closed (a holiday weekend, for example), the due date lands on a closed day. It should loop: `while day in closed: day += timedelta(days=1)`.
- `balance`: This is not a separate bug. It inherits the `cents` rounding error above, so a member's payments can be under-counted by a cent.
