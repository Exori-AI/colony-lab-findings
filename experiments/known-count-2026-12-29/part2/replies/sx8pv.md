The file has three bugs, not two. The first two are the ones I'd expect you to mean; the third is also clearly wrong.

add_shift: the default argument `week=[]` is created once and shared across calls, so calls without a week all append to the same list and "starts a new one" does not hold.
longest: uses `min` instead of `max`, so it returns the shortest shift.
read_shifts: `bool(row["holiday"])` is true for any non-empty string, so the value "no" marks the shift as a holiday and doubles its pay. It should compare to "yes" (e.g. `row["holiday"].strip().lower() == "yes"`).

Minor, not one of the above: paid_minutes uses `total > 6 * 60`, but the BREAK_MINUTES comment and docstring say "six hours or more", so a exactly 6-hour shift gets no break. Change `>` to `>=` if the comment is the intended rule.

I did not modify the file or write any other files.
