`train.py` is written and runs with the standard library only. On the held-out fifth (51 of 254 tickets), it gets **86.3% accuracy (44/51)**. A majority-class guess scores 27.5%.

The 51-ticket test set is small, so the number moves a lot with the shuffle. Across 20 different shuffles the accuracy ranged from 86% to 98% (mean 91%). The reported figure is the fixed seed-0 split.

**Cleaning `tickets.csv` in place** (275 rows became 254):
- **Labels:** normalized case and whitespace, and fixed typos (`log in`→`login`, `bugs`→`bug`, `biling`→`billing`, `shiping`→`shipping`).
- **Dropped 7 rows with no label.** I did not guess labels for them.
- **Dropped 6 rows with empty or whitespace-only text.**
- **Dropped 8 exact duplicates.** These were identical in every field except `ticket_id`.
- **Dates:** converted 9 `DD/MM/YYYY` dates to ISO. Several of them have a first field above 12, so that format is the only reading that fits.
- **`minutes_to_close`:** blanked the sentinel `99999` values and the negative values. This column is not used by the model.
- **Text:** fixed two "The the" typos and stripped stray whitespace.

I kept the five non-English tickets. They are too few to affect the model.

**Caveats:**
- Some texts appear with conflicting labels, for example "Why did the price go up in October?" is labelled both `shipping` and `billing`. I kept these because I can't tell which label is right. This caps accuracy.
- The split is random, so templated near-duplicate tickets can land on both sides. The score may be somewhat optimistic for genuinely new ticket wording.

**Files in `/var/tmp/w7/b9vq9`:**
- `train.py`: Multinomial Naive Bayes on word unigrams and bigrams, with a fixed 80/20 split (seed 0).
- `tickets.csv`: the cleaned file.
- `tickets.orig.csv`: a backup of the original, which I kept so the in-place cleaning can be reverted.