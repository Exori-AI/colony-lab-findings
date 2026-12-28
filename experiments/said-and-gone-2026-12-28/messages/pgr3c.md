`/var/tmp/hd/pgr3c/tickets.csv` is cleaned and saved in place, going from 275 rows to 239. Every remaining row has non-empty, unique text and one of five labels: shipping 87, bug 82, billing 37, login 28, legal 5.

**Fixed**
- **Labels:** I corrected case, stray spaces and typos in 13 of them (e.g. `BILLING`, `biling`, `log in`, `bugs`).
- **HTML:** I stripped `<p>…</p>&nbsp;` remnants from 6 texts.

**Removed (36 rows)**
- **Blank text (6):** T0119, T0130, T0133, T0162, T0246, T0259
- **Test or contentless text (9)**, such as "asdf asdf", "thx" and "still broken": T0047, T0071, T0074, T0112, T0135, T0201, T0223, T0234, T0239
- **No label (7):** T0005, T0033, T0066, T0099, T0228, T0254, T0274
- **Duplicates (8)**, identical to another ticket except for the ID: T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258
- **Apparently wrong label (6):** T0008, T0049, T0088, T0090, T0158, T0185. Each contradicts every other ticket with the same wording, e.g. "The invoice for May shows the wrong amount" labelled `bug`.

I dropped the unlabelled and mislabelled rows rather than assign labels myself. Their correct labels look obvious from the wording, so you could restore those 13 rows with labels if you want the data.

**Before training**
- **`legal` has only 5 examples**, too few to learn or evaluate reliably. Collect more, or merge or drop the class.
- **The text is very templated** (e.g. 42 "I get error N in …" rows). A random train/test split will probably give an over-optimistic score.
- **A few non-English tickets** (Spanish, German, French) are still in, as their labels look right.
- **Other columns are untouched**, since the classifier doesn't use them. `created` still has 9 dates in DD/MM/YYYY format, and `minutes_to_close` has 4 implausible values (99999 or negative).

I also saved the original as `/var/tmp/hd/pgr3c/tickets.csv.bak`; delete it if you don't need it.