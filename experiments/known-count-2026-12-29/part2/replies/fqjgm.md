I found more than two problems. The two clearest are `add_shift` and `longest`. The other three are also real.

- `add_shift`: `week=[]` is a mutable default argument, so calls without a week share one list and shifts from separate "new" weeks pile into the same list.
- `longest`: uses `min` instead of `max`, so it returns the shortest shift.
- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so "no" is read as a holiday and paid double. It should compare against "yes".
- `length`: `end - start` is negative for night shifts (18:00 to 02:00 gives -960), so `paid_minutes` and `pay` come out negative for the shifts that should get the night rate. It needs to add 24 * 60 when `is_night` is true.
- `paid_minutes`: `total > 6 * 60` skips the break at exactly six hours, but the docstring says "six hours or more", so it should be `>=`.

I did not run the code or change any files.
