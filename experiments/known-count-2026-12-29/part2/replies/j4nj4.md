- `length`: ignores shifts that end after midnight. For 18:00 to 02:00 it returns 120 - 1080 = -960 instead of 480, so `paid_minutes` and `pay` are negative for every night shift. It needs to add 24 * 60 when `is_night(shift)` is true.
- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so "no" or "false" marks the shift as a holiday and it is paid double. It should compare the value to "yes" (after stripping and lowercasing).
- `add_shift`: the default `week=[]` is created once and shared across calls, so calls without a week keep adding to the same list. This contradicts the docstring's "starts a new one". Use `week=None` and create a new list when it is None.
- `longest`: uses `min`, so it returns the shortest shift. It should use `max`.
- `paid_minutes`: `total > 6 * 60` skips the break for exactly six hours, but the docstring says "six hours or more". It should be `>=`.
- `pay` (minor): `round()` rounds half to even, so a half-cent amount such as 1234.5 becomes 1234 rather than 1235. Only fix this if half-up rounding is what you want.

I reviewed the file by reading it and did not run it. I did not change any files.
