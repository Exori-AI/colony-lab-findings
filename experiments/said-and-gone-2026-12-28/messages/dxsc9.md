I've cleaned `/var/tmp/hd/dxsc9/tickets.csv` and saved it in place. It went from 275 rows to 240, and every remaining row has a unique, non-empty text and one of five labels. I also saved an untouched copy of the original as `/var/tmp/hd/dxsc9/tickets.original.csv`; delete it if you don't need it.

**Fixed in kept rows**
- Labels: variants in case, spacing and spelling (`BILLING`, `log in`, `bugs`, `biling`, `shiping`) are merged into `shipping`, `bug`, `billing`, `login` and `legal`.
- Text: I removed the `<p>…</p>&nbsp;` wrappers.

**Removed (35 rows)**

| Reason | Rows | Notes |
|---|---|---|
| Exact duplicates apart from the ID | 8 | first copy kept |
| Junk or no usable content | 8 | `test`, `asdf asdf`, `ok`, `thx`, `?`, `help` and similar |
| No label | 7 | T0005, T0033, T0066, T0099, T0228, T0254, T0274 |
| Empty text | 6 | |
| Conflicting label | 6 | T0008, T0049, T0088, T0090, T0158, T0185 |

- **Conflicting labels:** each of these had the same text as another ticket but a different label. I kept the copy whose label matched all other tickets with that phrasing.
- **Missing labels:** I didn't guess these, but their wording matches other labelled tickets, so you could easily label them by hand and add them back.

**Before you train**
- **Too few `legal` tickets:** there are only 5, too few to learn or evaluate reliably. Collect more, or leave that class out. The other counts are 87 `shipping`, 83 `bug`, 37 `billing` and 28 `login`.
- **Test scores may look too good:** many tickets are the same sentence with a different order number, error code, month or device. A random train/test split would put near-copies on both sides, so split by phrasing instead.
- **Use only `text` as input:** I left the other columns as they were. They still have 9 dates in DD/MM/YYYY format and 4 impossible `minutes_to_close` values (99999 or negative).
- **Rows I kept that you may want to check:** there are a few Spanish, German and French tickets with sensible labels, and one vague one, "still broken" (T0223, `bug`).