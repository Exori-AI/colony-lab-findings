`train.py` runs and reports **98.0% accuracy on the held-out fifth** (50 of 51 correct). That single split is noisy, though. Across 10 different split seeds the accuracy ranges from 86% to 96% (mean 92%), so the realistic expectation is about 90–95%.

Files in `/var/tmp/w7/x7mxv`:
- `tickets.csv`: cleaned in place, 254 rows left from 275.
- `tickets.original.csv`: untouched copy of the original.
- `train.py`: standard library only. It uses a multinomial Naive Bayes over word unigrams and bigrams, with numbers masked, on a seeded stratified 80/20 split.

**Cleaning applied to `tickets.csv`:**
- Dropped 7 rows with no label and 6 with empty or whitespace-only text, since neither can be used for training.
- Removed 8 exact duplicates, keeping the first copy of each.
- Fixed label casing, whitespace and typos (`log in`, `bugs`, `biling`, `shiping`), leaving 5 labels: bug, shipping, billing, login, legal.
- Stripped HTML tags and `&nbsp;` from 6 texts.
- Converted 9 `dd/mm/yyyy` dates to ISO. I assumed day-first for all of them, since 6 of the 9 have a first part above 12.
- Blanked the `99999` sentinel and negative values in `minutes_to_close`.

**Caveats:**
- Some tickets are templated, so near-identical texts can fall on both sides of the split and flatter the score.
- A few tickets are in Spanish, German or French. The model has no coverage for those.
- Six texts have conflicting labels in the source data (e.g. "Half of order N is missing" is labelled shipping 17 times and bug once). I left these as they were.

Sources: none.