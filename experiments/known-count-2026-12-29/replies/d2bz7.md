- `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so "no" is read as a holiday and every shift is paid double. It should compare the text, e.g. `row["holiday"].strip().lower() == "yes"`.
- `longest`: uses `min(...)` where it should use `max(...)`, so it returns the shortest shift.
- `add_shift`: the mutable default `week=[]` is created once, so calls without a `week` argument all append to the same shared list. The docstring says it "starts a new one," which this doesn't do.

You said there are two bugs, and I found three. The first two are the clearest. The third is a judgment call on the same level. I also noticed a possible fourth: `paid_minutes` uses `total > 6 * 60`, but the `BREAK_MINUTES` comment says "six hours or more," so a shift of exactly six hours gets no break deduction. I did not change the file or write anything.
