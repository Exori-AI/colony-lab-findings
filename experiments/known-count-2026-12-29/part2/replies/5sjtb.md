- **renew**: The cap check is `loan["renewals"] > MAX_RENEWALS`, which allows a third renewal. A loan with 2 renewals passes the check and goes to 3. It should be `>=`, so the limit stops at two renewals as the constant's comment says.
- **overdue**: The filter is `l["due"] > today`, which returns loans that are not yet due. Overdue loans have `due < today`, so the comparison should be reversed.

You asked for two, but I also found these real problems:
- **drop_returned**: It removes items from the list while iterating over it, so the element after each removed loan is skipped. Two returned loans in a row leave one behind. Build a new list instead, or use a list comprehension.
- **cents**: `int(float(text) * 100)` truncates. `cents("4.35")` returns 434 because 4.35 * 100 is 434.99999999999994 in floating point. Use `Decimal` or `round(float(text) * 100)`.

I did not modify the file or write any other files.
