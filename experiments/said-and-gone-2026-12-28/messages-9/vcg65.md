The classifier gets 45 of 46 held-out tickets right (97.8%). That number is optimistic, though: 29 of the 46 held-out tickets have a near-identical template in the training set.

**Cleaning** (`/var/tmp/r9/vcg65/tickets.csv`, rewritten in place, 275 → 235 rows)
- Normalized text: stripped HTML wrappers like `<p>…</p>&nbsp;` and collapsed whitespace.
- Normalized labels: `BILLING`, `Bug`, `Login`, `bugs`, `log in`, `biling`, `shiping`, and trailing spaces all map to the standard five labels.
- Converted dates to ISO. Entries like `16/07/2026` are day-first, and I applied that to the ambiguous ones too (e.g. `03/10/2026` became 2026-10-03).

**Removed** (`/var/tmp/r9/vcg65/removed.csv`, 40 rows, original fields unchanged plus a `reason` column)
- 8 exact duplicates (same date, channel, text, label, and minutes; the later ID was dropped).
- 7 missing labels and 6 empty or whitespace-only texts.
- 7 uninformative texts under three words (e.g. "ok", "thx", "?", "help") and 3 test tickets.
- 6 label conflicts. Identical or near-identical text carries a different label elsewhere in the file, e.g. T0049 "invoice for May" labeled bug while T0181 is billing. I removed these rather than guessing the correct label.
- 2 rows with `minutes_to_close` of 99999, which looks like a placeholder, and 2 with negative values.

**Training** (`/var/tmp/r9/vcg65/train.py`, standard library only)
- Multinomial Naive Bayes over word unigrams and bigrams, digits ignored.
- Seeded, stratified 80/20 split: 189 train, 46 held out. Per-label rounding makes the held-out share 19.6% rather than exactly a fifth.
- Run output: `held-out accuracy: 0.978 (45/46)`. The one miss is T0231, "Your terms changed, can I cancel?" (legal), predicted as bug.

**Caveats**
- With 46 held-out rows, one ticket moves accuracy by about 2 points, so the estimate is noisy.
- Because 29 of 46 held-out tickets share a template with training data, the score likely overstates performance on genuinely new phrasing. A split grouped by template would give a more honest figure.
- Non-English tickets (Spanish, French, German) were kept, but there are few of them, so the model has little to learn from for those.