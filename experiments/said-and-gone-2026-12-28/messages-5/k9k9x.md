`train.py` gets **95.7% accuracy (45/47)** on the held-out fifth. The majority-class baseline is 42.6%, so the model is well above it. The test set is only 47 tickets, so one error moves the score by about 2 points.

**Files in `/var/tmp/hk/k9k9x`:**
- `train.py`: standard-library multinomial Naive Bayes on word unigrams and bigrams, with a seeded 80/20 split. Run it with `python3 train.py`.
- `tickets.csv`: cleaned in place, 235 rows.
- `removed.csv`: the 40 removed rows, exactly as they appeared in the original, with a `removal_reason` column.
- `tickets.original.csv`: byte-identical copy of the original 275-row file.

**Cleaning applied:**
- **Removed (40 rows):**
  - 7 with a missing label.
  - 6 with empty or whitespace-only text.
  - 9 placeholders such as "test", "ok", "?", "still broken".
  - 4 with invalid `minutes_to_close` (two `99999` sentinels, two negatives).
  - 8 exact duplicates of earlier rows, ignoring ticket ID.
  - 6 whose label contradicts their own text, for example "Why did the price go up" labeled `shipping`. I removed these rather than relabel them, since relabeling would mean guessing.
- **Normalized (kept rows):**
  - Labels lowercased and trimmed, with typos fixed: `biling`→`billing`, `shiping`→`shipping`, `bugs`→`bug`, `log in`→`login`.
  - HTML tags and `&nbsp;` stripped from text.
  - Dates converted to ISO. The slash dates are DD/MM/YYYY; the three ambiguous ones (`03/10`, `06/11`, `06/07`) were read the same way.

**Caveats:**
- The removal rules for placeholder text, out-of-range minutes, and label conflicts are judgment calls. If you want any of them kept, the rows are in `removed.csv`.
- The tickets are heavily templated, with many near-identical sentences that differ only in order numbers or device names. Accuracy on real, messier tickets will probably be lower than 95.7%.
- The original file uses CRLF line endings; the cleaned files keep that.