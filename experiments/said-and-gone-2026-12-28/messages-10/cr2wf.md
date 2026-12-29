Done. `train.py` gets **96% accuracy (48/50)** on the held-out fifth, against 36% for always guessing the most common label (`shipping`).

**Files in `/var/tmp/r10/cr2wf`:**
- `tickets_original.csv`: untouched copy of the original (sha256 `f256cbdc…7e2b`, unchanged after cleaning).
- `tickets.csv`: cleaned in place, 245 rows, CRLF line endings kept.
- `removed.csv`: the 30 removed rows, byte-for-byte as they were, with a `removal_reason` column.
- `train.py`: Naive Bayes on word unigrams and bigrams, with digits collapsed to `num`. Stratified 80/20 split, seed 42, standard library only.

**What the cleaning did:**
- **Removed 30 rows:**
  - 7 with no label.
  - 6 with empty or whitespace-only text.
  - 9 placeholders such as `test`, `ok`, `thx`, `?`, `asdf asdf`, and `still broken`.
  - 8 exact duplicates of an earlier ticket, ignoring ticket ID.
- **Fixed in place:**
  - Label spelling and case: `BILLING`, `Login`, `log in`, `bugs`, `biling`, `shiping`, and trailing spaces.
  - HTML tags and `&nbsp;` in 6 ticket texts.
  - Six unambiguous `DD/MM/YYYY` dates converted to ISO.
  - Blanked 4 out-of-range `minutes_to_close` values (`99999`, `-15`, `-3`).

**Things to know:**
- Three dates (T0115, T0128, T0136) are ambiguous, so I left them as they were. `created` is not a model input.
- Some labels look wrong, for example "Why did the price go up…" appears under both `billing` and `shipping`, and T0185 "Half of order 8203 is missing" is labelled `bug`. I did not correct these, so they remain in the training data.
- The legal class has only 5 rows in total, so it has about one held-out example. The 96% figure rests on 50 rows, so it is noisy, and the templated wording makes it optimistic for genuinely new complaints.
- Non-English tickets (German, Spanish, French) were kept. The model has few of them to learn from.