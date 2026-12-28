`train.py` runs and reports **97.9% held-out accuracy** (47 of 48 tickets) on the seed-0 split. That's against a 27% majority-class baseline. Across 10 different splits the accuracy ranges from 91.7% to 100%, averaging 95.8%, so treat the single number as approximate. The held-out set is only 48 rows, and many tickets are near-templates of each other.

**What I changed in `tickets.csv` (cleaned in place, now 239 rows):**
- Lowercased and corrected labels: `Login`, `log in`, `BILLING`, `biling`, `shiping`, `bugs`, and trailing spaces. The label set is now bug, shipping, billing, login, legal.
- Stripped HTML and `&nbsp;` from six texts (T0098, T0155, T0166, T0207, T0267, T0272).

**What I removed (36 rows, logged in `removed.csv` with a `reason` column):**
- 7 rows with no label and 6 with blank text.
- 8 placeholder texts such as "test", "ok", "?", "help".
- 4 rows with impossible `minutes_to_close`: two negative values and two 99999 sentinels.
- 8 exact text+label duplicates. The first occurrence was kept.
- 3 rows whose label contradicted at least three identical-template tickets: T0090, T0158, T0185.

**Files in `/var/tmp/hk/r5bfb`:**
- `tickets.original.csv` is the untouched copy, now read-only.
- `tickets.csv` is the cleaned data.
- `removed.csv` holds the 36 removed rows as they were, plus the reason.
- `train.py` is a standard-library multinomial Naive Bayes over word unigrams and bigrams, with digits collapsed. It uses an 80/20 split with a fixed seed.

**Left alone:**
- Mixed date formats in `created`, including ambiguous ones like `03/10/2026`. They don't affect the model.
- Some possible label noise I did not remove, because each case has only two similar tickets: T0049 ("invoice for May" labeled bug), T0088 (code-by-text labeled bug), and T0008 ("price went up" labeled shipping).
- Non-English tickets (German, Spanish, French), which the word-level model mostly ignores.