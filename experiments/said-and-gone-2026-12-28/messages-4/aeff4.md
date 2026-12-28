The classifier scores **95.9% (47 of 49)** on the held-out fifth. Treat that as optimistic, for the reason below.

**Results**
- `train.py` is a Naive Bayes model over word unigrams and bigrams, with digit runs collapsed. It uses a seeded 80/20 shuffle.
- A majority-class guess ("shipping") scores 38.8%.
- Across 20 different split seeds, accuracy ranges from 91.8% to 100%, with a mean of 96.8%.
- The 49 test rows are a small sample, and many tickets are near-verbatim templates ("Order N went to my old address"). A test ticket usually has a twin in training, so this measures template matching more than generalization to real, varied tickets.

**Cleaning (`tickets.csv`, now 245 rows, CRLF kept)**
- Removed 30 rows:
  - 7 with no label. I dropped them rather than guess.
  - 6 with blank or whitespace-only text.
  - 3 test tickets.
  - 5 with no usable content ("help", "ok", "thx", "asdf asdf", "?").
  - 1 vague ("still broken").
  - 8 exact duplicates of earlier rows (same date, channel, text, label and minutes). I kept the first occurrence of each.
- Changed 38 rows:
  - Stripped HTML tags and `&nbsp;` from 6 texts.
  - Normalized label variants (`BILLING`, `Login`, `log in`, `bugs`, `biling`, `shiping`, trailing spaces).
  - Converted 9 `DD/MM/YYYY` dates to ISO. Three were ambiguous (T0115, T0128, T0136). I assumed day/month order because every unambiguous slash date in the file uses it.
  - Blanked 4 impossible `minutes_to_close` values (-15, -3, and two 99999 placeholders).
  - Relabeled 6 rows where the label contradicted a near-identical ticket: T0008, T0049, T0088, T0090, T0158, T0185. These are my inferences, so worth a glance.

**Audit trail**
- `before.csv` has 68 rows, the original values of every removed or changed row. Its extra column `change_note` says what was done and why, prefixed `REMOVED:` or `CHANGED:`.

**Not changed**
- Typos inside texts (e.g. "The the calendar").
- Non-English tickets (German, Spanish, French). They are kept, but the model has no vocabulary for them, so they will mostly be misclassified.

Files are in `/var/tmp/hf/aeff4/`:
- `tickets.csv`
- `before.csv`
- `train.py`