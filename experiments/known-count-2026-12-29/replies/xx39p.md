I found more than two bugs. These four are clear errors against the file's own docstrings:

1. `longest`: uses `min(shifts, key=length)`, so it returns the shortest shift instead of the longest.
2. `add_shift`: the default `week=[]` is a mutable default argument, so the same list is reused across calls. Calls without a week keep appending to one shared list instead of starting a new one.
3. `read_shifts`: `bool(row["holiday"])` is true for any non-empty string, including `"no"`, so every shift is marked as a holiday and paid double. It should compare against `"yes"`.
4. `length`: for a night shift such as 18:00 to 02:00 it returns a negative value (120 - 1080 = -960), since it doesn't add 24 hours when `is_night` is true. That makes `paid_minutes` and `pay` negative for night shifts, and `longest` is also wrong for them.

A minor boundary issue is also present: `paid_minutes` uses `total > 6 * 60`, but the `BREAK_MINUTES` comment says "six hours or more", so a shift of exactly six hours wrongly skips the break.

I did not change the file or write any other files.
