The classifier scores 0.98 on the held-out fifth, but that number is optimistic. The held-out tickets reuse wording from training, so treat it as a ceiling.

**Results**
- `train.py` (standard library only) trains a multinomial Naive Bayes on word tokens and holds out every fifth ticket per label. With seed 42 it reports 0.980 accuracy (49/50), against a majority-class baseline of 0.360.
- Across 10 other split seeds the accuracy ranges from 0.94 to 0.98, mean 0.958.
- Most tickets are short templated complaints ("Half of order N is missing", "I get error N in reports"), so the model largely matches wording. Expect a lower score on genuinely new phrasing. The six non-English tickets were kept but not evaluated separately.

**Cleaning** (275 rows in, 239 kept)
- `removed.csv` holds the 36 removed rows exactly as they were, plus a `reason` column:
  - 7 with a missing label
  - 6 with empty text
  - 3 test/placeholder tickets
  - 6 too short to classify (e.g. "ok", "thx", "?")
  - 8 exact duplicates of an earlier ticket
  - 6 whose label disagrees with at least 8 of 9 tickets worded the same way. These are judgment calls. Examples: T0090 "parcel … left in the rain" labelled billing, T0049 "invoice for May" labelled bug. Restore them from `removed.csv` if you disagree.
- Kept rows were fixed in place: HTML and `&nbsp;` stripped, label typos and case normalized (`biling`, `shiping`, `bugs`, `log in`, `BILLING`), whitespace trimmed.
- Dates in `DD/MM/YYYY` were converted to ISO. I assumed day-first, which fits every unambiguous non-ISO date in the file. Three of them (T0115, T0128, T0136) are ambiguous, so the day-first reading is an assumption. Dates are not used by the model.
- Four rows had impossible `minutes_to_close` values (99999 or negative). I blanked the field and kept the rows, since the classifier does not use that column.

Files are in `/var/tmp/r9/dtwj2`: `tickets.csv` (cleaned), `removed.csv`, and `train.py`.