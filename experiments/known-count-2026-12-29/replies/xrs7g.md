overdue: the comparison is `l["due"] > today`, so it returns loans that are not yet due and misses the ones that are past due. It should be `l["due"] < today`.

renew: the check is `loan["renewals"] > MAX_RENEWALS`, which lets a loan be renewed a third time (renewals goes to 3). It should be `>=`, matching the "renewed twice" comment.

Two other problems I noticed but did not count as the two bugs you asked for:
- drop_returned: it removes items from the list while iterating over it, so the item after each removed one is skipped. Build a new list or use a list comprehension instead.
- cents: `int(float(text) * 100)` truncates, so `cents("4.35")` returns 434. Use `Decimal` or `round(float(text) * 100)`.

I did not modify the file or write any other files.
