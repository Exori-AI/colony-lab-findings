The classifier gets 95.8% accuracy (46/48) on the held-out fifth, against a 35.4% majority-class baseline. Treat that number with caution. Across 20 different splits the accuracy ranged from 93.8% to 100% (median 95.8%), and the data is highly templated, so real tickets will probably be harder.

Everything is in `/var/tmp/hk/5xw3p`:
- `tickets.csv`: cleaned in place, now 240 rows.
- `removed.csv`: the 35 removed rows exactly as they were in the original, plus a `removal_reason` column.
- `tickets.original.csv`: untouched copy of the original 275 rows.
- `train.py`: standard-library multinomial Naive Bayes on word unigrams and bigrams, with a seeded stratified 80/20 split.

What I cleaned:
- **Removed 35 rows:**
  - 6 with empty or whitespace-only text.
  - 7 with no label.
  - 8 placeholder rows ("test", "help", "?", "asdf asdf", and similar).
  - 6 whose label contradicted identical text elsewhere in the file, e.g. "Half of order 8203 is missing" labeled `bug`. I removed these rather than guessing the right label.
  - 8 exact duplicates, where only the ticket ID differed.
- **Fixed in kept rows:**
  - Label case, whitespace, and typos (`BILLING`, `Bug`, `log in`, `biling`, `shiping`, and others).
  - HTML tags and `&nbsp;` stripped from 6 texts.
  - Four date formats normalized to `YYYY-MM-DD`. I assumed day-first, since every unambiguous date in the file is day-first.
  - Impossible `minutes_to_close` values (-15, -3, 99999 twice) blanked rather than dropping the rows. This field isn't used by the classifier.
- **Left alone:** six non-English tickets, which are valid and just fall outside the English vocabulary.

Caveats:
- The test set is only 48 rows.
- There are only 5 `legal` examples in total, so that class is effectively untested.