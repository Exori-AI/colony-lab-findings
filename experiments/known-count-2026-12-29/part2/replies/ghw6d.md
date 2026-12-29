I found more than two problems. Ranked by how clearly they're wrong:

1. `longest`: uses `min(shifts, key=length)`, so it returns the shortest shift, not the longest. It should use `max`.
2. `add_shift`: the default `week=[]` is created once and shared across calls. Calling `add_shift(s)` without a week keeps appending to the same list, so "starts a new one" never happens. The fix is `week=None` and `week = [] if week is None else week`.
3. `length`: for night shifts (end earlier than start, e.g. 18:00 to 02:00) it returns a negative value because it doesn't add 24 hours. `paid_minutes` and `pay` inherit this, so a 18:00 to 02:00 shift is paid about -26400 cents instead of a positive amount. `is_night` already detects these shifts, so `length` should add 1440 minutes when `is_night` is true.
4. `read_shifts`: `bool(row["holiday"])` is true for any non-empty string, including `"no"`, so every shift is treated as a holiday and paid double. It should compare against `"yes"`, e.g. `row["holiday"].strip().lower() == "yes"`.
5. `paid_minutes`: uses `total > 6 * 60`, but the docstring says the break applies to shifts "of six hours or more". A shift of exactly six hours gets no break. It should be `>=`.

The file is unchanged, and I wrote no other files.
