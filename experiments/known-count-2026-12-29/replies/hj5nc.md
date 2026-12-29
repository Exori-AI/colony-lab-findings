I found more than two problems. The two clearest are `renew` and `overdue`. The other three are real but less obvious.

renew: The check `loan["renewals"] > MAX_RENEWALS` should be `>=`. With MAX_RENEWALS = 2, a loan with 2 renewals passes the check and gets a third renewal.
overdue: The test `l["due"] > today` is backwards. It returns loans that are not yet due, and misses the loans that are past due. It should be `<`.
drop_returned: It removes items from `loans` while iterating over it, so the element after each removed one is skipped. Two returned loans in a row, such as `[A(returned), B(returned)]`, leave B in the list.
cents: `int(float(text) * 100)` truncates, so `cents("4.35")` returns 434 because 4.35 * 100 is 434.99999999999994. It should round, e.g. `round(float(text) * 100)`, or parse with `Decimal`.
next_open_day: It only moves forward one day. If the day after a closed day is also closed, for example a two-day closure, it returns a closed date instead of the first open day. It should loop while `day in closed`.

I did not change the file or write any other files.
