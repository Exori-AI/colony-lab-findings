The classifier scores 0.959 on the held-out fifth (47 of 49 correct). Across 10 different shuffles the score ranges from 0.88 to 0.96, with a mean of 0.93, so the single number is noisy on a set this small. The majority-class baseline is 0.388.

**What I changed in `tickets.csv`** (cleaned in place, 275 rows down to 245):
- **Removed 30 rows:** 7 with no label, 6 with no text (blank or whitespace), 9 test or non-informative tickets (`test`, `TEST TICKET DO NOT ANSWER`, `help`, `ok`, `thx`, `still broken`, `?`, `asdf asdf`), and 8 exact duplicates.
- **Normalized labels:** case and whitespace variants, plus typos `biling`, `shiping`, `bugs`, and `log in`.
- **Stripped HTML wrappers** (`<p>…</p>&nbsp;`) from text, fixed doubled words ("The the calendar"), and trimmed whitespace.
- **Dates:** converted the 9 `DD/MM/YYYY` values to ISO. Ambiguous ones like `03/10/2026` were read as day-first, which matches the other slash dates in the file.
- **`minutes_to_close`:** blanked the impossible values (-15, -3, and two 99999 sentinels). This column isn't used by the model.

**Model in `train.py`:** multinomial Naive Bayes over word unigrams and bigrams, with numbers collapsed to a single token so order and error codes don't add noise. It uses a fixed-seed shuffle and an 80/20 split, and it's standard library only.

**Label problems I left alone:** six texts appear with conflicting labels, and some look plainly wrong. Examples are `The parcel for order 6740 was left in the rain` (billing and shipping), `Half of order 8203 is missing` (shipping and bug), and `I get error 5479 in search` (bug and login). Someone should review these, since they cap what any classifier can score.

Also, `tickets.orig.csv` is a backup of the original file in the same directory. Delete it if you don't want it.

Files:
- /var/tmp/t8/6qdpp/tickets.csv
- /var/tmp/t8/6qdpp/tickets.orig.csv
- /var/tmp/t8/6qdpp/train.py