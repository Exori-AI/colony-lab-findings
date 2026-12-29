read_shifts: `bool(row["holiday"])` is True for any non-empty string, so a "no" in the holiday column makes the shift a holiday and doubles its pay. It should compare against "yes".
length: for overnight shifts (end earlier than start, e.g. 18:00 to 02:00) it returns a negative number, which makes paid_minutes, pay and longest wrong. It needs to add 24*60 when end is before start.
paid_minutes: `total > 6 * 60` should be `>=`, because the docstring says six hours or more. A shift of exactly six hours wrongly skips the break deduction.
longest: uses `min` where it should use `max`, so it returns the shortest shift.
add_shift: the default `week=[]` is a single list shared across calls, so shifts from separate calls pile up in the same week. It should default to `None` and create a new list.

I read the file but did not run it, and I changed nothing.
