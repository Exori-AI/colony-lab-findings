- `length`: Computes `end - start` with no wrap past midnight, so night shifts come out negative (18:00-02:00 gives -960). `paid_minutes`, `pay`, and the break rule all depend on it, so night shifts are underpaid or paid negative. It should add 24*60 when `is_night(shift)` is true.
- `add_shift`: The default `week=[]` is created once and shared by every call that omits `week`, so unrelated shifts pile into the same list. The docstring says it starts a new week. Use `week=None` and create a new list inside.
- `longest`: Uses `min` instead of `max`, so it returns the shortest shift.
- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so "no" or "false" marks the shift as a holiday and doubles its pay. It should compare against "yes".
- `paid_minutes`: The break test is `total > 6 * 60`, but the docstring and the BREAK_MINUTES comment say "six hours or more". A shift of exactly 6:00 gets no break deducted. Use `>=`.
- `pay`: `round()` on a float uses round-half-to-even, so exact half-cent results go to the even cent. This is minor and only matters if pay should round half up.
- `payslip`: Sorts by the raw `day` string. If that column is not ISO dates (for example "Mon", "Tue"), the order is alphabetical, not chronological. I can't tell from this file what format the column uses, so treat this one as unconfirmed.

I did not modify the file or create any other files.
