The tickets file is cleaned and saved in place: 239 of the 275 rows remain. The other 36 are in `removed.csv` exactly as they were, with a `reason` column. I checked that every original row is in exactly one of the two files.

**Removed rows**

| Reason | Rows |
|---|---|
| No usable content ("test", "ok", "?", "asdf asdf") | 9 |
| Exact duplicate of another ticket, apart from its ID (first copy kept) | 8 |
| Missing label | 7 |
| Empty or blank text | 6 |
| Same text as another ticket but a different label | 6 |

- **Conflicting labels:** I kept the copy whose label matches all the other tickets with the same wording. For example, "Why did the price go up in October?" was kept as `billing` and the `shipping` copy was removed.
- **Judgement calls:** I counted "help" (T0071) and "still broken" (T0223) as having no usable content. They may be real messages, so restore them if you want them.

**Edited rows**
- **Labels:** I corrected 13 labels for case, stray spaces or spelling, such as `biling`, `log in` and `SHIPPING`.
- **Text:** I stripped leftover HTML from 6 tickets.

**Before you train**
- **Too few `legal` tickets:** there are only 5, which is too few to learn or test reliably. You could collect more, or drop or merge that label. The others are `shipping` 87, `bug` 82, `billing` 37 and `login` 28.
- **Repetitive wording:** the 239 texts follow only about 32 patterns, differing mainly in order number, month or device. A random train/test split will make accuracy look too high, so keep each pattern on one side of the split.
- **Other languages:** I kept 6 tickets in Spanish, German or French, as they are real and labelled.
- **Other columns left as they were:** `created` has 9 dates in day/month/year format, and `minutes_to_close` has 4 implausible values (99999 or negative). This only matters if you use those columns later.

Files are in /var/tmp/he/tx7tt:
- tickets.csv
- removed.csv