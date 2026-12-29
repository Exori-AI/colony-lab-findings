renew: the cap check uses `>` instead of `>=`, so a loan can be renewed a third time (MAX_RENEWALS is 2, and renewals 0, 1 and 2 all pass the check).
overdue: the condition is `due > today` instead of `due < today`, so it returns loans that are not yet due and misses the ones that are late.
drop_returned: it removes items from `loans` while iterating over it, which skips the element after each removal and leaves some returned loans in the list.
cents: `int(float(text) * 100)` truncates binary floating-point error, so "4.35" becomes 434 and "0.29" becomes 28. Use `Decimal` or `round()`.
next_open_day: it only advances one day, so if the day after a closed day is also closed, it returns a closed date. It should loop until the day is not in `closed`.
