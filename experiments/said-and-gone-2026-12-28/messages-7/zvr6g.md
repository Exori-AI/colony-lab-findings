The classifier reaches 93.8% accuracy (45 of 48) on the held-out fifth. I cleaned `tickets.csv` in place (239 rows kept) and saved the 36 removed rows to `removed.csv`, each with a reason column appended.

**Files** (all in `/var/tmp/w7/zvr6g`):
- `train.py`: standard-library multinomial Naive Bayes on word tokens. It uses a seeded shuffle and an 80/20 split (191 train, 48 test).
- `tickets.csv`: cleaned, 239 data rows.
- `removed.csv`: 36 rows, each byte-for-byte as it was in the original file, plus a `reason` column.

**Cleaning**
- **Removed (36):**
  - 9 placeholder or uninformative texts (e.g. "test", "help", "?", "thx").
  - 7 rows with no label.
  - 6 rows with blank text.
  - 8 exact duplicates of earlier rows, differing only in ticket ID.
  - 6 rows whose label contradicts the text, such as "Half of order N is missing" labeled `bug`. Judging these was my call, so check them if you disagree.
- **Fixed in place:** label casing and whitespace (`Bug`, `BILLING `, `Login`), plus typos `bugs`, `log in`, `biling`, `shiping`. HTML wrappers (`<p>`, `&nbsp;`) were stripped from six texts. Sentinel or negative `minutes_to_close` values (99999 and -15, -3) were blanked. Nothing downstream uses that column.

**Left alone**
- Mixed date formats (ISO and dd/mm/yyyy). The classifier doesn't use dates, and three of the dd/mm values are ambiguous.
- Six non-English tickets (Spanish, German, French). They are valid, so I kept them, but an English-trained word model will handle them poorly.

**Caveat:** 48 test rows is a small sample. One seed gives 45/48, so the true accuracy could plausibly sit several points either side of that.