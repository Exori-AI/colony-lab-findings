- read_shifts: `bool(row["holiday"])` is True for any non-empty string, so "no", "false", or "0" all mark the shift as a holiday and double its pay. Compare against accepted yes-values instead.
- length: For night shifts (end before start, e.g. 18:00 to 02:00) it returns a negative value (-960 instead of 480). It should add 1440 minutes when `is_night(shift)` is true. This also makes `paid_minutes` and `pay` negative for night shifts, and breaks `longest`.
- paid_minutes: The break test is `total > 6 * 60`, so a shift of exactly six hours gets no break. The docstring says "six hours or more", so it should be `>=`.
- pay: `round()` on a float uses round-half-to-even, so an exact half-cent rounds down to the even cent. This is minor. If the convention is half-up, use `Decimal` with `ROUND_HALF_UP`.
- add_shift: The default `week=[]` is created once and shared, so calls without a week all append to the same list and shifts leak between weeks. Use `week=None` and create a new list inside the function.
- longest: It uses `min` where it should use `max`, so it returns the shortest shift.
- payslip: It sorts by the raw `day` string. If days are not ISO dates (e.g. "Mon", "Tue"), the order is alphabetical rather than chronological. This only matters if the input format is not ISO.

I did not modify the file or write any other files.
