I wrote `train.py` and cleaned `tickets.csv` in place. The classifier scores **95.9% on the held-out fifth** (47 of 49 rows), against a 38.8% baseline for always guessing the most common label (`shipping`).

The 49-row test set is small, so the number moves with the shuffle. Across 20 different shuffle seeds, accuracy ranged from 85.7% to 98.0%, with a mean of 93.3%. The script uses seed 0.

**Files in /var/tmp/r10/ggwh8**
- `train.py`: multinomial Naive Bayes on word unigrams and bigrams, with digit runs folded to one token. Standard library only. Run it with `python3 train.py`.
- `tickets.csv`: cleaned, 245 rows. Still CRLF, same columns.
- `removed.csv`: the 30 removed rows, with their original values and a `reason` column.
- `tickets.original.csv`: untouched copy. Its SHA-256 matches the original.

**What I removed (30 rows)**
- 7 with no label.
- 6 with empty or whitespace-only text.
- 9 with uninformative text, such as "help", "ok", "thx", "?", "still broken", or "asdf asdf". Three of these are "test" tickets.
- 8 exact duplicates (same date, channel, text, and label as an earlier row).

**What I cleaned in kept rows**
- 13 label variants were normalized: `Login`, `BILLING`, `biling`, `shiping`, `log in`, `bugs`, trailing spaces, and so on.
- 6 texts had HTML wrappers and `&nbsp;` stripped.
- 4 impossible `minutes_to_close` values were blanked, not removed: two 99999 sentinels and two negative values.
- 9 slash dates were converted to ISO. Six were unambiguously day-first. For the other three (`03/10`, `06/11`, `06/07`), I assumed day-first to match the rest of the file.

**Things I left alone**
- Label noise I could not verify. Examples: T0049 ("invoice... wrong amount") labeled `bug`, T0185 ("Half of order 8203 is missing") labeled `bug`, and T0158 ("I get error...") labeled `login`. Some of these may hurt accuracy.
- About six non-English tickets (Spanish, German, French). I kept them as real tickets. The bag-of-words model will likely handle them poorly.

The cleaning was a one-off inline run, so it isn't saved as a script in the folder. The original copy plus the description above is enough to reproduce it.