I found three clear bugs and one possible discrepancy, so the file has more than the two you mentioned. Listed by function:

- `longest`: uses `min(shifts, key=length)`, so it returns the shortest shift instead of the longest. It needs `max`.
- `add_shift`: the default `week=[]` is created once and shared across calls. Calling `add_shift(s)` without a week appends to the same list every time, so separate weeks leak into each other. The default should be `None`, with a new list created inside the function.
- `read_shifts`: `bool(row["holiday"])` is true for any non-empty string, including `"no"`. Every shift is therefore treated as a holiday and paid double. It should compare to `"yes"`, e.g. `row["holiday"].strip().lower() == "yes"`.
- `paid_minutes` (minor, possibly intended): the docstring says the break applies to "six hours or more", but `if total > 6 * 60` skips the break for exactly six hours. Use `>=` if the docstring is right.
