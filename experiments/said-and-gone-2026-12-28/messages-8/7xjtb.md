The classifier scores 96.2% on the held-out fifth (50 of 52), against a 26.9% majority-class baseline. Across 10 different split seeds the mean is 94.4%, ranging from 86.5% to 100%, so the 52-row test set makes the exact figure noisy.

**Files in `/var/tmp/t8/7xjtb`:**
- `tickets.csv`: cleaned in place (262 rows, down from 275).
- `tickets.original.csv`: byte-identical copy of the original, made before any edits.
- `train.py`: multinomial Naive Bayes over unigrams and bigrams, standard library only. It shuffles with seed 42, holds out 20% (52 rows), trains on the other 210, and prints the accuracy.

**Cleaning applied:**
- Dropped 7 rows with no label and 6 rows with empty or whitespace-only text.
- Normalized label typos and casing: `log in`→`login`, `bugs`→`bug`, `biling`→`billing`, `shiping`→`shipping`, plus case and trailing-space variants.
- Converted 9 DD/MM/YYYY dates to ISO. The day was in the first position in all 6 unambiguous cases and never in the second, so I read them as day-first.
- Blanked `minutes_to_close` where it was negative or the 99999 sentinel. The rows themselves were kept.
- Collapsed extra whitespace in text.

**Caveats:**
- Seven texts appear under two different labels (for example "Why did the price go up in October?" is labeled both `billing` and `shipping`). I left them in because I can't tell which label is correct, and they cap achievable accuracy.
- The two misses on the seed-42 split were "still broken" (true `bug`, predicted `shipping`) and a Spanish sentence "No puedo entrar en mi cuenta" (true `login`, predicted `shipping`). The model is bag-of-words, so non-English tickets it has never seen will be weak. The file also contains at least one German ticket.
- The cleaned CSV is written with LF line endings; the original used CRLF.