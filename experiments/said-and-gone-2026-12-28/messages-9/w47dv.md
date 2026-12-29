`train.py` gets **43 of 46 correct (93.5%)** on the held-out fifth. The split is seeded and uses 186 training rows. With only 46 test rows, the margin of error is roughly ±4 points, so treat this as a rough estimate.

**Cleaning (`tickets.csv`, in place):** 275 rows became 232.
- **Removed 43 rows**, all logged in `removed.csv` with the original values and a `reason` column:
  - 7 with no label, 6 with empty or whitespace-only text.
  - 9 junk or placeholder tickets ("test", "ok", "thx", "?", "help", "asdf asdf", etc.).
  - 4 with impossible `minutes_to_close` values (-15, -3, and two 99999 sentinels).
  - 9 exact duplicates of earlier tickets, ignoring the ticket ID.
  - 9 where the label contradicted identical wording with a clear majority (e.g. "I get error 5479 in search" tagged `login` when 9 of 10 similar tickets say `bug`). Only the minority row was dropped.
  - 6 where identical wording had conflicting labels with no majority (e.g. both "Why did the price go up in October?" rows, and both "The invoice for May shows the wrong amount" rows). I dropped both rather than guess.
- **Kept but normalized:** stripped HTML tags and `&nbsp;` from 7 texts, collapsed "The the" in one text, and fixed label casing and typos (`Bugs`→`bug`, `log in`→`login`, `biling`→`billing`, `shiping`→`shipping`, trailing spaces).
- **Left alone:** the `created` column has mixed DD/MM and MM/DD formats, and some dates are ambiguous. It isn't a model input, so I didn't touch it.

**Judgment calls you may want to revisit:**
- Dropping rows for `minutes_to_close` is stricter than the classifier needs, since that column isn't a feature. Those four rows are recoverable from `removed.csv`.
- Some removed rows may have had correct labels, notably the two `Half of order 8203 is missing` rows and the conflict-group rows above.
- Spanish and German tickets remain. The model has few examples of them and will probably miss those.

**Files in `/var/tmp/r9/w47dv`:**
- `train.py`: multinomial Naive Bayes on word unigrams and bigrams, standard library only.
- `tickets.csv`: cleaned, 232 rows.
- `removed.csv`: 43 removed rows with reasons.
- `tickets.orig.csv`: a backup of the original file that I made before cleaning. Delete it if you don't need it.