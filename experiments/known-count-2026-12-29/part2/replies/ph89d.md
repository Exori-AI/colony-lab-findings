- `length`: For night shifts (end earlier than start, e.g. 18:00 to 02:00) it returns a negative number (-960 instead of 480 minutes). `paid_minutes` and `pay` inherit this, so night shifts get negative pay. It should add 24 * 60 when the shift wraps past midnight.
- `add_shift`: The default `week=[]` is created once and shared across calls, so calls without a week all append to the same list. Shifts leak into "new" weeks, contrary to the docstring.
- `longest`: Uses `min`, so it returns the shortest shift. It should use `max`.
- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, including "no" or "false", so ordinary shifts get paid double. It should compare against "yes" (or whatever the file actually uses).
- `paid_minutes`: The check `total > 6 * 60` gives no break to a shift of exactly six hours, but the docstring says "six hours or more". It should be `>=`.
- `pay`: Rounds a float with `round()`, which rounds exact half-cents to the nearest even cent rather than up. This is minor. Integer arithmetic or `Decimal` with ROUND_HALF_UP would match "rounded to the nearest cent" more clearly.

I did not change the file or write any other files.
