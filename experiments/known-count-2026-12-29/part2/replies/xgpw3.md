You asked for two bugs, but I count five. Most certain first:

overdue: The comparison is inverted (`l["due"] > today`). It returns loans that are still within their due date and skips the ones actually past due. It should be `<`.
renew: The check `loan["renewals"] > MAX_RENEWALS` allows a third renewal (renewals goes 0, 1, 2, 3). It should be `>=`.
drop_returned: It calls `loans.remove()` while iterating over the same list, which skips the element after each removal. Two returned loans in a row leave the second one in the list. Build a new list instead.
cents: `int(float(text) * 100)` truncates, so `'4.35'` becomes 434 because `4.35 * 100` is `434.99999999999994`. Use `Decimal` or `round()`.
next_open_day: It advances only one day. If the day after a closed day is also closed, the due date lands on a closed day. It should loop until the day is open.

I did not change the file or write any other files.
