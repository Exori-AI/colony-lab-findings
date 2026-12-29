1. `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so a "no" marks the shift as a holiday and doubles its pay. It should compare against "yes".
2. `length`: For night shifts (end before start, e.g. 18:00 to 02:00) it returns a negative number because it never adds 24 * 60. That skips the break in `paid_minutes` and gives wrong pay in `pay`.
3. `paid_minutes`: The test is `total > 6 * 60`, but the docstring says "six hours or more", so an exactly six-hour shift gets no break. It should be `>=`.
4. `pay`: `round()` on a float rounds half to even, so a half-cent such as 362.5 becomes 362 instead of 363. Use `Decimal` with `ROUND_HALF_UP` or integer arithmetic.
5. `add_shift`: The mutable default `week=[]` is shared across calls, so calls without a week all append to the same list instead of starting a new one. Use `week=None` and create the list inside the function.
6. `longest`: It uses `min`, so it returns the shortest shift. It should use `max`.
7. `payslip`: It sorts by the `day` string, so if days are weekday names like "Fri" and "Mon", the order is alphabetical rather than chronological. This is only a bug if the CSV uses names; ISO dates would sort correctly. I can't see the input format, so this one is uncertain.
8. `read_shifts`: The file is opened as `utf-8`, so a CSV saved with a byte-order mark (common when exported from Excel) gives the first header as `\ufeffname`, and `row["name"]` raises `KeyError`. Using `utf-8-sig` fixes it. This also depends on the input file, so it is uncertain.

Items 1 to 6 are clear from the code alone. Items 7 and 8 depend on the input data. I did not change the file or write any other files.
