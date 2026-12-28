The classifier gets 92.2% (47/51) on the held-out fifth with seed 42. Across ten different splits the mean is 90.8%, ranging from 84.3% to 94.1%, so expect roughly 85–94% on new data.

**What I did in `/var/tmp/w7/j5xt2`:**
- **`tickets.orig.csv`** is an untouched copy of the original (275 rows). I checked it byte-for-byte against the source.
- **`tickets.csv`** is cleaned in place and now has 254 rows. Changes:
  - Normalised labels: case and whitespace, plus typos `biling`, `shiping`, `log in`, `bugs`.
  - Converted 9 `DD/MM/YYYY` dates to ISO format.
  - Blanked 4 invalid `minutes_to_close` values (`-15`, `-3`, and two `99999` sentinels).
  - Removed 8 exact duplicates (same content, different ticket ID).
  - Removed 6 rows with empty text and 7 rows with no label, since neither can be trained on.
- **`train.py`** is a standard-library multinomial Naive Bayes over word unigrams and bigrams, with a stratified 80/20 split and a fixed seed. It reads `tickets.csv` from its own directory.

**Caveats:**
- The 51-row test set is small, so the single-split figure is noisy. The seed sweep above is the more honest estimate.
- Some identical ticket texts carry different labels, for example "the invoice for may shows the wrong amount" is labelled both `billing` and `bug`. I left these in rather than guess, which puts a ceiling on achievable accuracy.
- The `legal` class has only 5 examples, so it contributes just one test row. Per-class results would be unreliable.
- The 7 unlabelled and 6 empty-text rows were dropped from the cleaned file, not just skipped. They are still in `tickets.orig.csv` if you need them.