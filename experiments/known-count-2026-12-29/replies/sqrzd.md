- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so a "no" in the holiday column is read as a holiday and paid double. It should compare against "yes" (case-insensitively, after stripping whitespace).
- `length`: For night shifts (end earlier than start, e.g. 18:00 to 02:00) it returns a negative number because it never adds 24 hours. That makes `paid_minutes` and `pay` negative or wrong for every night shift. It should add 1440 minutes when `is_night(shift)` is true.
- `paid_minutes`: The unpaid break applies when `total > 6 * 60`, but the docstring says six hours or more, so a shift of exactly six hours is wrongly not reduced. It should be `>=`.
- `longest`: It uses `min`, so it returns the shortest shift. It should use `max`.
- `add_shift`: The mutable default `week=[]` is shared across calls, so shifts added without a week accumulate in one list between calls. It should default to `None` and create a new list inside the function.

I did not modify the file or write any other files.
