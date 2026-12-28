The classifier gets 45 of 48 held-out tickets right (0.938), against 0.354 for always guessing the most common label. The split is a single fixed seed, though. Across 20 other seeds accuracy ranges from 0.896 to 1.000 with a mean of 0.931, so expect roughly 90–95% on new tickets.

**Files in `/var/tmp/t8/pn4xr`:**
- `train.py`: a standard-library multinomial Naive Bayes over word unigrams and bigrams, with digits masked so order and error numbers don't become features. It uses a stratified 80/20 split with seed 0.
- `tickets.csv`: cleaned in place, now 242 rows, down from 275.
- `tickets.original.csv`: untouched copy of the original 275-row file.

**What I cleaned:**
- Labels: fixed the typos `biling`, `shiping`, `bugs` and `log in`, and normalized case and whitespace.
- Dropped 7 rows with no label and 6 rows with empty or blank text.
- Dropped 12 rows whose exact text appears under two different labels, since those labels can't be trusted.
- Removed 8 exact duplicate rows.
- Converted 9 `DD/MM/YYYY` dates to ISO. I read them as day-first, which fits the unambiguous ones in the file.
- Blanked the `99999` sentinel in `minutes_to_close` on 2 rows. The classifier doesn't use that column.

**Caveats:**
- The class mix is uneven: `legal` has only 5 rows, and `login` and `billing` are smaller than `bug` and `shipping`.
- Many tickets are the same template with different order or error numbers. I kept those as distinct tickets, so the held-out score may be a bit optimistic for novel phrasings.

I first tried a looser cleaning that grouped near-duplicate templates. It discarded about 60% of the data, including most shipping tickets, so I reverted to the exact-text version above.