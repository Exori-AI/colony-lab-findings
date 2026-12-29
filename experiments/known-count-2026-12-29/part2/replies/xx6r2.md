- add_shift: `week=[]` is a mutable default, created once and shared by every call. Calls without a week all append to the same list, so it never "starts a new one" as the docstring says.
- longest: uses `min` instead of `max`, so it returns the shortest shift.
- length: doesn't handle overnight shifts. For end < start (e.g. 18:00 to 02:00) it returns a negative number because it never adds 24 hours. That makes paid_minutes and pay negative for night shifts, and the break check is skipped for them too.
- paid_minutes: `total > 6 * 60` should be `>=`. The docstring says "six hours or more", so a shift of exactly six hours gets no break deducted.
- read_shifts: `bool(row["holiday"])` is True for any non-empty string, so "no" or "false" marks a shift as a holiday and doubles its pay.
- pay: `round()` uses round-half-to-even, not the round-half-up that "nearest cent" usually implies. This is minor and only matters on exact half-cent amounts.

The file is unchanged and I wrote no other files.
