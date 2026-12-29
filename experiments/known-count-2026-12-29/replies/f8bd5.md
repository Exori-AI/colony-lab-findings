- `renew`: The check `loan["renewals"] > MAX_RENEWALS` lets a loan go past the limit. It should be `>=`. With `MAX_RENEWALS = 2`, a loan gets renewed at 0, 1, and 2, so it reaches 3 renewals when the comment says two.
- `overdue`: The filter `l["due"] > today` returns loans whose due day is still in the future. It should be `l["due"] < today`, so it returns only loans past their due day.

I also noticed two other problems that you didn't ask about, in case they matter for the fix:
- `drop_returned`: It removes items from the list while iterating over it, so the item after each removed one is skipped. Two returned loans in a row will leave one behind. Building a new list (or using a slice copy) avoids this.
- `cents`: `int(float(text) * 100)` truncates through floating point, so `"4.35"` becomes 434 because `4.35 * 100` is 434.99999... Rounding with `Decimal` or `round(float(text) * 100)` fixes it.

I did not modify the file or write any other files.
