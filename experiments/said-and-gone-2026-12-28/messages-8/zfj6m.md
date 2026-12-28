The classifier gets 94% accuracy on the held-out fifth: 47 of 50 tickets correct, against a 36% majority-class baseline. The 50-ticket test set is small, though. Across 20 different random splits the accuracy ranged from 88% to 98% (mean 94%).

**Cleaning (done in place on `tickets.csv`):**
- Started with 275 rows and kept 245.
- Dropped 7 rows with no label, 13 with empty or uninformative text (e.g. "help", "ok", "?", whitespace-only), 2 test tickets, and 8 duplicates (same text and label).
- Normalized labels: `bugs`→`bug`, `biling`→`billing`, `log in`→`login`, `shiping`→`shipping`, and fixed case and trailing-space variants.
- Stripped HTML tags and `&nbsp;` from text, and collapsed repeated words ("The the" → "The").
- Converted `dd/mm/yyyy` dates to ISO. The three ambiguous slashed dates were read as day-first, matching the unambiguous ones.
- Blanked `minutes_to_close` where it was negative or the 99999 sentinel.
- The original is saved as `/var/tmp/t8/zfj6m/tickets.csv.orig`.

**Still in the data:** six texts carry conflicting labels, e.g. "Why did the price go up in October?" is labeled both shipping and billing. I left these as they are. Some other labels look wrong too, such as "I get error 5479 in search" marked login. I did not relabel anything. The label noise probably costs some accuracy.

**Model:** `train.py` is a multinomial Naive Bayes over word unigrams and bigrams (digits dropped), with a stratified 80/20 split and a fixed seed. Run it with `python3 /var/tmp/t8/zfj6m/train.py`.