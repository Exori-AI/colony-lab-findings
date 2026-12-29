- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so "no" or "false" marks a shift as a holiday and pays it double. It should compare the value to "yes".
- `add_shift`: the default `week=[]` is created once and shared across calls, so calls without a week keep adding to the same list. The docstring says a call without a week starts a new one, which is false. Use `week=None` and create a new list when it is None.
- `length`: it does not wrap past midnight, so a night shift like 18:00-02:00 gives -960 minutes. That makes `paid_minutes` and `pay` wrong (pay can come out negative) and skips the break logic. It also affects `longest`. It should add 24*60 minutes when end is before start.
- `longest`: it calls `min`, so it returns the shortest shift. It should use `max`.
- `paid_minutes`: the test `total > 6 * 60` is strict, but the docstring says the break applies to shifts of six hours or more, so a 6-hour shift gets no break. It should be `>=`.
- `pay`: `round()` rounds exact half-cents to the even cent (for example 72.5 becomes 72). This is minor and only matters if you expect half-up rounding.

I did not change the file or write any other files.
