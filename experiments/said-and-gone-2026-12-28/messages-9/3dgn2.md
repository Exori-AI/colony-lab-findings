`train.py` gets 48/48 (100%) on the held-out fifth, but that number is optimistic. The tickets are highly templated, and across 20 other random splits accuracy ranged from 91.7% to 100% (mean 96.8%). A majority-class baseline gets 33.3% on the same held-out set.

**Cleaning (in place):** `tickets.csv` went from 275 rows to 239.

- **Removed 36 rows**, all logged in `removed.csv` with their original values and a `reason` column:
  - 8 duplicates (same channel, date, text and label as an earlier row)
  - 7 with a missing label
  - 6 with empty or whitespace-only text
  - 9 placeholder or junk texts ("test", "help", "ok", "thx", "?", "asdf asdf", "still broken", and similar)
  - 6 where the label contradicts the text (for example, "Why did the price go up?" labeled `shipping`). I removed these rather than guessing the correct label.
- **Fixed in kept rows:**
  - Labels: case, trailing spaces, and typos (`Login`, `BILLING`, `biling`, `shiping`, `bugs`, `log in`) normalized to the five classes.
  - Text: HTML tags and `&nbsp;` stripped, and the repeated "The the" fixed.
  - Dates: the `DD/MM/YYYY` values became ISO. I read these as day-first because every slash date with a first part above 12 is day-first. The model doesn't use dates.
  - `minutes_to_close`: negative values and the 99999 sentinel blanked (4 cells). The model doesn't use this column either.

**Model:** `train.py` is a multinomial Naive Bayes over word unigrams and bigrams, with digits dropped so order and error numbers aren't features. It uses a seeded 80/20 split (seed 42) and prints the accuracy and any misclassified tickets.

**Files:**
- `/var/tmp/r9/3dgn2/train.py`
- `/var/tmp/r9/3dgn2/tickets.csv`
- `/var/tmp/r9/3dgn2/removed.csv`