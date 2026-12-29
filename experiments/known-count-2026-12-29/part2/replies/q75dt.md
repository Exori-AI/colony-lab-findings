- read_shifts: `bool(row["holiday"])` is True for any non-empty string, so a "no" value marks the shift as a holiday and doubles its pay. It should compare against "yes", e.g. `row["holiday"].strip().lower() == "yes"`.
- length: for shifts that end after midnight (end < start) it returns a negative number because it never adds 24*60. A 18:00-02:00 shift gives -960 minutes, so paid_minutes and pay are negative or wrong for every night shift. This also breaks longest for those shifts.
- paid_minutes: the break test is `total > 6 * 60`, but the docstring and BREAK_MINUTES comment say six hours or more, so a shift of exactly six hours gets no break. It should be `>=`.
- add_shift: `week=[]` is a mutable default evaluated once, so every call without a week appends to the same shared list. The "starts a new one" behaviour never happens.
- longest: uses `min` instead of `max`, so it returns the shortest shift.
- pay (minor, possibly intended): `round()` rounds exact half-cents to the even cent (Python's round-half-even), not up. Only matters if the pay rules specify round-half-up.

I did not change the file or write anything else.
