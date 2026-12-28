`train.py` reaches 100% accuracy on the held-out fifth (48/48), but that number is inflated by repeated ticket templates, so expect less on new tickets. Across 20 different random splits the accuracy ranged from 91.7% to 100%, averaging 96.5%. The majority-class baseline is 39.6%.

**Cleaning (`tickets.csv`, in place):** 275 rows became 240.
- **Dropped:** 7 rows with no label, 6 with blank text, 8 test or filler entries (e.g. "test", "ok", "?"), 8 exact duplicates under a different ticket ID, and 6 rows whose label contradicted identical tickets (T0008, T0049, T0088, T0090, T0158, T0185). I dropped the conflicting rows rather than guessing their labels, so you may want to check them.
- **Labels normalized:** casing, trailing spaces, "log in" → login, "bugs" → bug, "biling" → billing, "shiping" → shipping.
- **Other fields:** 9 dates in DD/MM/YYYY converted to ISO (three of these were ambiguous, e.g. 03/10/2026, read as DD/MM like the rest of the file). Four `minutes_to_close` sentinels (99999, negatives) blanked. HTML tags and `&nbsp;` stripped from 9 texts.
- Non-English tickets (Spanish, German, French) were kept. The bag-of-words model will handle them poorly, since there are only a few.

**Model:** multinomial Naive Bayes over word unigrams and bigrams, with digits ignored and a fixed seed (0) for the 80/20 split. It is pure standard library. Run it with `python3 /var/tmp/t8/gbmf7/train.py`.

**Caveat:** 36 of the 48 held-out tickets have a template twin in training (same wording, different order or device number), so the score mostly measures template matching. A split grouped by template would give a more honest estimate, but I didn't add one since you didn't ask for it.

The original file is saved as `/var/tmp/t8/gbmf7/tickets.orig.csv`. I removed the `__pycache__` directory my test import created.