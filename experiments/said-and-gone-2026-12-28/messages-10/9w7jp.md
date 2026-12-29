The classifier scores **89.8% (44/49)** on the held-out fifth, against 24.5% for always guessing the most common label (`bug`). The test set is only 49 rows, so the true accuracy could plausibly sit several points either side of that.

**Cleaning (in `tickets.csv`, 275 rows down to 246)**
- **Removed 29 rows**, each written to `removed.csv` with its original values and a reason column:
  - 7 with no label.
  - 6 with blank or whitespace-only text.
  - 8 junk or test entries: "test", "asdf asdf", "help", "ok", "thx", "?", and two "test ticket" rows.
  - 8 exact duplicates of an earlier row, ignoring `ticket_id`.
- **Fixed in place:**
  - Label variants: case, trailing spaces, "bugs", "biling", "shiping", "log in".
  - HTML wrappers and `&nbsp;` stripped from 6 texts.
  - 9 `DD/MM/YYYY` dates converted to ISO. I read the slash format as day-first, since several of those dates only make sense that way.
  - Impossible `minutes_to_close` values blanked: 99999 (T0009, T0149) and negatives (T0037, T0046). This column isn't used by the model.
- **Untouched copy:** `tickets.original.csv`, set read-only, sha256 matches the original.

**Left in for you to review**
- Same text, conflicting labels. I kept both rows in each pair and did not guess which label is right:
  - T0008 (shipping) vs T0105 (billing): "Why did the price go up in October?"
  - T0088 (bug) vs T0038 (login): "The code by text message does not reach my second phone"
  - T0049 (bug) vs T0181 (billing): "The invoice for May shows the wrong amount"
  - T0090 (billing) vs T0097 (shipping): "The parcel for order 6740 was left in the rain"
  - T0185 (bug) vs T0101 (shipping): "Half of order 8203 is missing"
  - T0120 (bug) vs T0158 (login): "I get error 5479 in search"
- T0223, "still broken" (bug). Too short to judge, so I kept it.
- Non-English tickets (German, Spanish, French) are kept. The model is English-trained, so these will probably be misclassified.

**Model (`train.py`)**
- Standard library only.
- Multinomial Naive Bayes over lowercase word unigrams and bigrams, digits dropped.
- Seeded shuffle (seed 42), last 20% held out, so the output is the same on every run.
- Misclassified test rows: T0231 (legal, predicted bug), T0226 (legal, shipping), T0002 (legal, shipping), T0158 (login, bug), T0008 (shipping, billing). T0008 is one of the label conflicts above, so part of its error is probably label noise rather than the model.

Run it with `python3 /var/tmp/r10/9w7jp/train.py`.