- `renew`: The limit check is off by one. It uses `loan["renewals"] > MAX_RENEWALS`, so a loan with 2 renewals passes the check and gets a third. It should be `>=`.
- `overdue`: The comparison is inverted. It uses `l["due"] > today`, so it returns loans that are not yet due. Past-due means `l["due"] < today`.

The file has other problems you may want to check, though they weren't among the two you named:
- `drop_returned`: Removing items from `loans` while iterating over it skips the element after each removed one, so some returned loans stay in the list.
- `cents`: `int(float(text) * 100)` truncates on float error. For example, `cents("4.35")` returns 434 because 4.35 * 100 is 434.99999999999994.
- `next_open_day`: It moves forward only one day, so if two consecutive days are closed, it returns a closed day.

I didn't modify the file or write any other files.
