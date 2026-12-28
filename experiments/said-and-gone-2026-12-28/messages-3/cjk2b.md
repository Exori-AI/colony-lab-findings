The ticket file is cleaned and ready for training: `tickets.csv` went from 275 rows to 240. The 35 rows I took out are in `removed.csv`, unchanged, with a `reason` column. I read both files back, and every original ticket is in exactly one of them.

**Removed (35)**

| Reason | Rows |
|---|---|
| Exact duplicate apart from the ticket ID (first copy kept) | 8 |
| No usable content ("test", "asdf asdf", "ok", "thx", "?", "help") | 8 |
| Missing label | 7 |
| Empty or whitespace-only text | 6 |
| Same text as another ticket but a different label | 6 |

For the six label conflicts, I kept the copy whose label matches how similar tickets are labelled. For example, "Half of order 8203 is missing" stays as `shipping`, and the `bug` copy is out.

**Edited in place (19 rows)**
- **Labels:** 13 variants such as `BILLING`, `biling`, `log in`, `bugs` and `shiping` were merged into the five real labels.
- **Text:** I stripped `<p>` tags and `&nbsp;` from 6 rows. The original versions of these 19 edited rows aren't saved anywhere.

**Labels now**

| shipping | bug | billing | login | legal |
|---|---|---|---|---|
| 87 | 83 | 37 | 28 | 5 |

**Before you train**
- **`legal` is very small:** five examples are too few to learn or test reliably. Get more, or leave that label out.
- **Many tickets are near-identical:** they differ only in an order number, error code, month or device. A random train/test split will make the score look better than it is, so split by sentence pattern instead.
- **Kept on purpose:** six non-English tickets (Spanish, German and French) and one vague one, "still broken" (T0223, `bug`).
- **Other columns are untouched:** 9 dates are still in DD/MM/YYYY format, and 4 `minutes_to_close` values are impossible (T0009 and T0149 are 99999, T0037 and T0046 are negative). This only matters if you use those columns.

I briefly kept a helper script in `/tmp`, outside the folder you specified, and have since deleted it. No other files outside the folder were changed.

Files are in /var/tmp/he/cjk2b:
- tickets.csv
- removed.csv