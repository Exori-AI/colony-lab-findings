`train.py` gets **95.8% accuracy** on the held-out fifth (46 of 48 tickets). The majority-class baseline is 35.4%.

**Cleaning `tickets.csv` in place** (the original is saved as `/var/tmp/t8/x7p5v/tickets.orig.csv`, unchanged). The file went from 275 rows to 242:
- Normalized labels: fixed case and whitespace, and mapped the typos `biling`, `shiping`, `bugs`, and `log in` to their canonical labels.
- Dropped 7 rows with a blank label and 6 with blank text.
- Dropped 12 rows whose identical text carried conflicting labels, since the correct label is unknowable. Also removed 8 same-label duplicates so no text appears in both train and test.
- Converted the 9 DD/MM/YYYY dates to ISO. I assumed day-first throughout the file, which is consistent with the six dates where the first field is above 12.
- Blanked 4 impossible `minutes_to_close` values (two 99999 sentinels, two negatives). That column isn't used by the model.
- Kept the Spanish and German tickets, since they're valid tickets.

**Training** (`/var/tmp/t8/x7p5v/train.py`, standard library only): a multinomial Naive Bayes over word unigrams and bigrams, trained on a stratified 80/20 split with seed 42 (194 train, 48 held-out).

Caveats:
- The held-out set is small, so the number is noisy. Across five other split seeds, accuracy ranged from 93.8% to 97.9%.
- The `legal` class has only 5 examples, so there is just one in the test set and its accuracy tells us almost nothing.