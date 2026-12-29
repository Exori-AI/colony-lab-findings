The classifier scores 45/47 (0.957) on the held-out fifth. The cleaned data has 235 rows, and the script is at `/var/tmp/r10/wdbww/train.py`.

**Files in `/var/tmp/r10/wdbww`:**
- `tickets_original.csv`: untouched copy of the original 275-row file.
- `tickets.csv`: cleaned in place, 235 rows.
- `removed.csv`: the 40 removed rows, as they were, with a `reason` column.
- `train.py`: standard library only. It uses a fixed-seed 80/20 shuffle and a multinomial Naive Bayes over word unigrams and bigrams, with digits dropped.

**What was removed (40 rows):**
- 8 exact duplicates of an earlier row (same text, label, date, channel, and minutes).
- 7 with a missing label.
- 6 with empty or whitespace-only text.
- 9 placeholder or junk texts ("test", "ok", "thx", "?", "help", "still broken", and similar).
- 4 with invalid `minutes_to_close` (-15, -3, or the 99999 sentinel). This field isn't a model feature, so these rows are dropped as corrupt records, not because they would hurt training.
- 6 whose label contradicts the wording used everywhere else in the file. Examples: "Why did the price go up" labeled shipping, and "Half of order is missing" labeled bug. I removed these instead of guessing a corrected label.

**Fixed in place (rows kept):**
- Labels: casing, trailing spaces, and typos (`BILLING`, `Login`, `biling`, `shiping`, `bugs`, `log in`).
- Text: HTML tags, `&nbsp;`, and extra whitespace stripped.
- Dates: `dd/mm/yyyy` converted to ISO. I read these as day-first, which matches every unambiguous slash date in the file. Dates aren't used by the model.

**Results:**
- Held-out accuracy: 45/47 = 0.957.
- Majority-class baseline: 0.404.
- Across 20 different shuffle seeds, accuracy ranges from 0.915 to 1.000 (mean 0.969). The 47-row test set is small, so treat 0.96 as a rough figure.

**Caveats:**
- The tickets are heavily templated. Many held-out tickets share wording with training tickets, so real new tickets will likely score lower.
- `legal` has only 5 rows, and 6 non-English tickets are kept. The model has little to learn from for either.