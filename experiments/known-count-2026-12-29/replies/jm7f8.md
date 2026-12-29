- `length`: subtracts start from end without wrapping past midnight, so night shifts like 18:00-02:00 give -960 minutes instead of 480. That makes `paid_minutes` and `pay` negative for every shift where `is_night` is true, and the break rule never applies to them.
- `paid_minutes`: the break test is `total > 6 * 60`, but the docstring says six hours or more, so a 360-minute shift gets no break deducted. It should be `>=`.
- `longest`: uses `min`, so it returns the shortest shift. It should use `max`.
- `add_shift`: the mutable default `week=[]` is shared across calls, so calls without a week keep appending to the same list instead of starting a new one.
- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, including "no" or "false", so ordinary shifts get double pay. It should compare the value to "yes" (after stripping whitespace and lowercasing).
- `pay`: `round()` rounds half to even, not half up, so some half-cent amounts round down. This is minor and may be acceptable; it is noted only in case half-up is expected.

I did not modify the file or write any other files.
