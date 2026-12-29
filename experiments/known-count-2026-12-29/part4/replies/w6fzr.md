read_shifts: `bool(row["holiday"])` is True for any non-empty string, so "no" or "false" is treated as a holiday and paid double. It should compare against "yes".
length: for overnight shifts (end earlier than start, e.g. 18:00 to 02:00) it returns a negative number. It should add 24 * 60 when end < start. This makes paid_minutes, pay and payslip wrong for night shifts, including negative pay.
paid_minutes: the break test is `total > 6 * 60`, but the docstring and BREAK_MINUTES comment say "six hours or more", so a 6:00 shift gets no break. It should be `>=`.
add_shift: the mutable default `week=[]` is shared across calls, so calls without a week keep appending to the same list instead of starting a new one. The default should be `None`, with a new list created inside the function.
longest: uses `min` where it should use `max`, so it returns the shortest shift.
