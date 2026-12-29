1. `next_open_day`: It only skips one closed day. If the day after `day` is also in `closed`, it returns a closed date. It should loop while `day in closed`.
2. `renew`: The check `loan["renewals"] > MAX_RENEWALS` allows a third renewal, since the count reaches 3 before it is refused. It should be `>=`.
3. `overdue`: The condition `l["due"] > today` returns loans that are not yet due, the reverse of what the docstring says. It should be `<`.
4. `drop_returned`: It calls `loans.remove()` while iterating over the same list, which skips the element after each removed one, so some returned loans stay in the list. Build a new list or use a slice/comprehension instead.
5. `cents`: `int(float(text) * 100)` truncates binary floating-point error, so `'4.35'` gives 434 (4.35 * 100 is 434.99999...). Use `round(float(text) * 100)` or `Decimal`.
