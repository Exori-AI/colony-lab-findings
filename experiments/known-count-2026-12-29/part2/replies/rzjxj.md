I found four bugs, not two. The first two are the clearest:

- `overdue`: the filter is `l["due"] > today`, which keeps loans that are not yet due. It should be `<`, so overdue loans are those whose due date is before today.
- `renew`: the check is `loan["renewals"] > MAX_RENEWALS`, which allows a third renewal (the count goes 0, 1, 2, then 3 is still allowed). It should be `>=`.
- `drop_returned`: it removes items from `loans` while iterating over it, so the loop skips the element after each removal. Two returned loans in a row leave the second one behind. Build a new list with a comprehension instead.
- `cents`: `int(float(text) * 100)` truncates binary float error, so `'4.35'` gives 434 and `'0.29'` gives 28. Use `Decimal` or `round(float(text) * 100)`.

I did not modify the file or create any other files.
