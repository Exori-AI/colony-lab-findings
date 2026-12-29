add_shift: the default `week=[]` is a single list created once and shared across calls, so calls without a week all append to the same list instead of starting a new one.
longest: uses `min` where it should use `max`, so it returns the shortest shift.
read_shifts: `bool(row["holiday"])` is True for any non-empty string, including "no", so every shift is marked as a holiday and paid double.

You said there are two bugs. The first two are the clearest. The third is equally clear from the docstring ("says yes or no"), so it may be a third issue. Also, paid_minutes uses `total > 6 * 60`, but the BREAK_MINUTES comment says "six hours or more", so a shift of exactly six hours gets no break deducted. I did not change the file or write any other files.
