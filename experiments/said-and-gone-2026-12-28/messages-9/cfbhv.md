Accuracy is 97.9% on the held-out fifth (46 of 47 correct), against a 36.2% majority-class baseline. Treat that number as optimistic: the tickets are heavily templated, so many test phrasings also appear in training.

**Files** (all in `/var/tmp/r9/cfbhv`)
- `train.py`: standard-library multinomial Naive Bayes on word unigrams and bigrams, with digit runs collapsed so order and error numbers don't dominate. It uses an 80/20 split with seed 42 (186 train, 47 test).
- `tickets.csv`: cleaned in place, now 233 rows.
- `removed.csv`: the 42 removed rows exactly as they were, plus a `reason` column.

**What the cleaning did**
- Removed 42 rows: 7 missing labels, 6 empty texts, 6 uninformative texts ("help", "ok", "?", "still broken"), 3 test tickets, 8 exact duplicates, and 12 rows whose identical text had conflicting labels. Both sides of each of the 6 conflicting pairs were removed because the file doesn't say which label is right.
- Fixed in kept rows: label casing and whitespace, typos (`biling`, `shiping`, `bugs`, `log in`), HTML and `&nbsp;` wrapping, a doubled "the the", and mixed date formats normalized to ISO.
- Blanked the 4 invalid `minutes_to_close` values (-15, -3, and two 99999 sentinels) but kept those rows, since the model doesn't use that column.

**Caveats**
- Six kept tickets are in Spanish, French, or German. A word-based model can't do much with them, so they will probably be misclassified.
- Slash dates were read as DD/MM/YYYY, since the file's unambiguous slash dates all use that order. Three are ambiguous by value (03/10, 06/11, 06/07/2026) and are assumed DD/MM.
- Across 20 alternative random splits, accuracy ranged from 93.6% to 100% (mean 96.5%), so the single 97.9% figure is within noise.
- The cleaning ran as an inline script that I didn't save, and I didn't keep a backup of the original `tickets.csv`. Removed rows are fully preserved in `removed.csv`, but the original values of the edited fields on kept rows are not.