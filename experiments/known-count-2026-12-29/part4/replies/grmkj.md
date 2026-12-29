1. `read_shifts`: `bool(row["holiday"])` is True for any non-empty string, so a row saying "no" is treated as a holiday and paid double.
2. `length`: a night shift (end earlier than start, e.g. 18:00 to 02:00) gives a negative length because it never adds 24 hours. This feeds into `paid_minutes` and `longest`.
3. `paid_minutes`: the break is applied only when `total > 6 * 60`, but the docstring says six hours or more, so an exactly 6-hour shift gets no break. The comparison should be `>=`.
4. `pay`: `paid_minutes * rate / 60` is a float, and `round()` uses round-half-to-even, not the nearest cent with ties rounded up as the docstring implies. Ties can land on the lower cent (e.g. 1232.5 becomes 1232).
5. `add_shift`: `week=[]` is a mutable default argument, so every call without a `week` argument appends to the same shared list. The docstring's "starts a new one" is false.
6. `longest`: uses `min` instead of `max`, so it returns the shortest shift. It also raises `ValueError` on an empty list.
7. `payslip`: sorts by `s["day"]` as a string. If `day` holds weekday names, the order is alphabetical (Fri, Mon, Sat, Sun, Thu, Tue, Wed) rather than chronological. This is only a bug if the column holds names rather than ISO dates.
8. `read_shifts`: opens the file with `encoding="utf-8"`, so a CSV saved with a byte-order mark (common from Excel) gives the first header as `"\ufeffname"`, and `row["name"]` raises `KeyError`. This is only a bug if such files occur; `utf-8-sig` would handle them.

Items 4, 7 and 8 depend on the input format or on how strictly "nearest cent" should be read, so confirm those before fixing. I did not change the file or write anything else.
