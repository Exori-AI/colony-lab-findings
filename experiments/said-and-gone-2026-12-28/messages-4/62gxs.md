The classifier scores 95.7% on the held-out fifth (45 of 47 correct). A majority-class guess scores 36.2%.

Files are in `/var/tmp/hf/62gxs`:
- `tickets.csv`: cleaned in place, 239 rows left (from 275).
- `before.csv`: the 36 removed rows and 19 changed rows, with their original values and a `what_was_done_and_why` column.
- `train.py`: standard library only. It uses Naive Bayes on word unigrams and bigrams, with a stratified, seeded 80/20 split.

**What I cleaned**
- **Removed 36 rows:**
  - 7 with no label.
  - 6 with empty or whitespace-only text.
  - 9 placeholder or test entries (for example "test", "help", "ok", "?").
  - 8 exact duplicates of an earlier row (same text and label).
  - 6 whose label contradicted a strong majority of near-identical tickets. Examples: T0090 "parcel left in the rain" labelled billing, T0185 "Half of order is missing" labelled bug. These are dropped rather than relabelled, so you can review them in `before.csv`.
- **Changed 19 kept rows:** normalised label case, spacing and typos ("BILLING", "Login ", "biling", "shiping", "log in", "bugs"), and stripped HTML tags and `&nbsp;` from text.
- **Left alone:** `created` (mixed date formats, some ambiguous such as 06/11/2026) and `minutes_to_close` (negative and 99999 values). The model doesn't use either column.

**Caveats**
- The held-out set is only 47 rows, so the accuracy has a few points of noise.
- Many tickets are near-templates of each other, so the held-out rows have close matches in training. Accuracy on genuinely new wording will likely be lower.