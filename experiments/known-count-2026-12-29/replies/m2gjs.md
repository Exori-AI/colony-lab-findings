I found five problems, not two. The first two are the clearest. The others are also wrong, and the fixer should check them.

add_shift: The mutable default `week=[]` is shared across calls, so calls without a week keep appending to the same list and a "new" week includes earlier shifts.
longest: It uses `min` where it should use `max`, so it returns the shortest shift.
read_shifts: `bool(row["holiday"])` is True for any non-empty string, including "no", so every shift is paid as a holiday at double rate.
length: It doesn't wrap past midnight, so a night shift like 18:00-02:00 gives -960 minutes and negative pay. It needs to add 24*60 when `end < start`.
paid_minutes: It uses `total > 6 * 60`, but the docstring says "six hours or more", so a shift of exactly six hours gets no break deduction.

I didn't change the file or write anything else.
