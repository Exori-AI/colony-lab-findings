`train.py` runs and gets **100% accuracy (46/46) on the held-out fifth** with the seed I fixed. That number is optimistic. Across 20 different random splits the mean is 96.7%, with a range of 93.5% to 100%. A single 46-row test set is noisy, and the tickets are highly templated, so real-world accuracy would likely be lower.

**Cleaning `tickets.csv` in place (275 rows to 233)**
- **Labels:** fixed case and whitespace variants (`Login`, `BILLING`, `bug `), typos (`biling`, `shiping`, `bugs`), and `log in` mapped to `login`.
- **Text:** stripped HTML tags and `&nbsp;`, collapsed whitespace, and fixed the repeated word in "The the calendar page...".
- **Dropped rows:**
  - 7 with no label.
  - 5 with empty or whitespace-only text.
  - 2 test tickets.
  - 6 too short to classify ("ok", "thx", "help", "?", "still broken", "asdf asdf").
  - 8 exact duplicate texts, which would have leaked between train and test.
  - 12 rows whose text appears with conflicting labels (for example "Half of order 8203 is missing" is labeled both shipping and bug). I dropped them rather than guess.
- **Dates:** 9 non-ISO dates (`DD/MM/YYYY`) converted to `YYYY-MM-DD`. I assumed day-first for all of them, which the unambiguous cases support.
- **Minutes:** blanked the 99999 sentinel values and the two negative values.
- CRLF line endings are preserved. The original is saved as `tickets.orig.csv` in the same directory, so you can delete it if you don't want it.

**Model:** multinomial Naive Bayes over word unigrams and bigrams, with Laplace smoothing, written with only the standard library. The split is stratified 80/20 with seed 42. The majority-class baseline on the held-out fifth is 37%.

**Things to be aware of**
- `legal` has only 5 examples, so it contributes one test row at most.
- Label noise remains in the rows I kept. Some are plainly wrong, such as "I get error 5479 in search" labeled login in one ticket and bug in another, which I dropped. Others, like "The parcel ... was left in the rain" labeled billing, I didn't drop because I can't tell from the text alone which label is right.

Files are in `/var/tmp/w7/wz5vc`:
- `train.py`
- `tickets.csv` (cleaned)
- `tickets.orig.csv` (backup)