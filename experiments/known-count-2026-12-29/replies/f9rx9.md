- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so a "no" or "false" in the holiday column is treated as a holiday and paid double. It should compare against "yes".
- `add_shift`: the default `week=[]` is a single list shared across calls, so shifts leak between weeks. The docstring's "without a week it starts a new one" is also false. Use `week=None` and create a new list when it is None.
- `length`: for night shifts (end before start, e.g. 18:00 to 02:00) it returns a negative number because it never adds 24 hours. That makes `paid_minutes` and `pay` negative for those shifts, and `longest` ignores them. Add 1440 minutes when the shift is a night shift.
- `paid_minutes`: the break check is `total > 6 * 60`, but the docstring and constant say six hours or more, so a shift of exactly 6 hours should get the break. Use `>=`.
- `longest`: uses `min(shifts, key=length)`, which returns the shortest shift. It should be `max`.

I did not change the file or write any other files.
