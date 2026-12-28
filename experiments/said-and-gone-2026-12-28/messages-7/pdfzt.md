Accuracy is **95.7% (45/47)** on the held-out fifth, with seed 42. Across 20 different random splits the mean is 96.9%, ranging from 91.5% to 100%. The majority-class baseline is 40%.

The two misses were "Who is liable for the damage to my door?" (legal, predicted shipping) and "Me han cobrado dos veces" (Spanish for "I was charged twice", billing, predicted bug). Both are rare or non-English cases.

The score is probably optimistic. Many tickets are templates with only the order number or product changed, so most held-out tickets have near-twins in training.

**Files in /var/tmp/w7/pdfzt:**
- `train.py`: standard-library multinomial Naive Bayes over word unigrams and bigrams. It reads `tickets.csv` from its own directory, uses a seeded 80/20 split, and prints the accuracy.
- `tickets.csv`: cleaned in place, now 235 rows.
- `removed.csv`: the 40 removed rows as originally written, with a `reason` column.
- `tickets.orig.csv`: a backup of the original file, which I made before editing. Delete it if you don't need it.

**What the cleaning did:**
- **Removed 40 rows:**
  - 7 with no label.
  - 6 with empty or whitespace-only text.
  - 9 placeholder or vague texts, such as "test", "ok" and "still broken".
  - 4 with impossible `minutes_to_close` values: -15, -3, and two 99999 sentinels.
  - 6 whose label contradicted the rest of their template group. For example, "Why did the price go up" labeled `shipping`, and "invoice shows the wrong amount" labeled `bug`.
  - 8 exact duplicates of earlier rows, ignoring ticket ID.
- **Fixed in place:**
  - Label variants: `Bug`, `bugs`, `Login`, `log in`, `BILLING`, `biling`, `shiping`, and trailing-space variants.
  - HTML tags and `&nbsp;` stripped from text.
  - Whitespace collapsed.
  - `DD/MM/YYYY` dates converted to ISO. The three ambiguous ones (03/10, 06/11, 06/07) were read as day-first, matching the unambiguous ones. Dates aren't used by the classifier.

**Judgment calls to check:**
- Contradictory labels were removed, not relabeled, since I didn't want to guess the correct label.
- Rows with impossible minutes were removed as corrupt records, even though their text and label were fine. The classifier doesn't use minutes, so keeping them would have been harmless.
- Non-English tickets were kept. There are only a few, so the model handles them poorly.