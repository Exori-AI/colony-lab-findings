The classifier scores 0.958 on the held-out fifth (46 of 48 correct). The majority-class baseline is 0.271.

**Files in `/var/tmp/r10/4tmbf`:**
- `train.py`: standard-library multinomial Naive Bayes over words and bigrams, numbers collapsed to one token. It uses a seeded shuffle and holds out 20% of rows.
- `tickets.csv`: cleaned in place, 242 rows, same header and CRLF line endings.
- `removed.csv`: the 33 removed rows, byte-for-byte as they were in the original, plus a `reason` column.
- `tickets_original.csv`: untouched copy of the original. Its SHA-256 matches the original.

**What the cleaning did:**
- **Removed (33 rows):** 7 missing labels, 6 empty or whitespace-only texts, 8 exact duplicates (same text, label, and date as an earlier row), 4 test or placeholder texts, 4 texts under two words, and 4 rows with `minutes_to_close` negative or 99999. The last rule is a judgment call, since the model never uses that column. Restoring those rows would be a one-line change.
- **Fixed in place:** 6 texts with HTML wrappers and `&nbsp;`, 13 label variants (case, trailing spaces, and the typos `biling`, `bugs`, `shiping`, `log in`), and 9 `dd/mm/yyyy` dates converted to ISO. The day-first reading is confirmed by unambiguous dates such as `16/07/2026`.

**Caveats:**
- The held-out set is only 48 rows, so one error moves accuracy by about 2 points. Treat 0.958 as a rough estimate.
- Many tickets are templated, so the held-out rows often share wording with training rows. That makes the number optimistic for genuinely new ticket wording.
- I did not fix label errors that I noticed but cannot verify. Examples: "Half of order 8203 is missing" is labeled `bug` (T0185), "The parcel ... left in the rain" is labeled `billing` (T0090), and "Why did the price go up in October?" is labeled `shipping` (T0008). These are still in `tickets.csv`.
- A few texts are in German, French, or Spanish. They were kept, but the English-trained model will handle them poorly.