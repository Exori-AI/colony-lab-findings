I cleaned the tickets, wrote the classifier, and ran it. Held-out accuracy is 0.94 (47 of 50), against a 0.36 majority-class baseline.

**Files (all in /var/tmp/he/nvb4d):**
- `tickets.csv`: cleaned in place, 245 rows kept (from 275).
- `removed.csv`: the 30 removed rows as they were, plus a `reason` column.
- `train.py`: standard library only. It reads `tickets.csv` from its own directory, makes a seeded, label-stratified 80/20 split, and trains a multinomial Naive Bayes over word unigrams and bigrams. Digits are dropped, so order and error numbers don't count as features.

**Removed (30 rows):** 7 with a missing label, 6 with empty text, 5 with no usable content (`ok`, `thx`, `?`, `help`, `still broken`), 4 test or placeholder entries, and 8 exact duplicates (all fields except `ticket_id` matched an earlier row).

**Changed in kept rows (not logged in removed.csv):**
- Label typos and variants were normalized: case, stray spaces, `log in`, `bugs`, `biling`, `shiping`.
- HTML tags and `&nbsp;` were stripped from the text.
- Three DD/MM/YYYY dates were converted to ISO. The day-first reading is confirmed by the other rows in that format.
- `minutes_to_close` values of -15, -3 and 99999 were blanked. The classifier doesn't use that column.

**Caveats:**
- The 0.94 comes from one 50-row split, so the margin of error is roughly ±7 points.
- Some labels look wrong and I left them in place. Examples: T0090 (parcel left in the rain, labelled `billing`), T0185 (order missing, labelled `bug`), T0158 (error in search, labelled `login`), and T0088 (code by text not arriving, labelled `bug`).
- A few tickets are in Spanish, French, or German. The model only sees English vocabulary, so those will mostly be misclassified.