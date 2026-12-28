The classifier gets 93.9% accuracy on the held-out fifth (46 of 49 tickets). Predicting the most common class (`shipping`) scores 38.8%.

**Files in `/var/tmp/w7/d4tfr`:**
- `tickets.orig.csv`: untouched copy of the original (275 rows, same bytes as the source).
- `tickets.csv`: cleaned in place, now 245 rows.
- `train.py`: standard library only. Multinomial Naive Bayes over word unigrams and bigrams, with a seeded 80/20 split (seed 42).

**Cleaning applied:**
- **Dropped 30 rows:** 7 with no label, 6 with blank text, 9 placeholder or junk tickets (e.g. "test", "help", "ok", "thx", "?"), and 8 exact duplicates.
- **Labels normalized:** case and whitespace fixed, plus typos `biling`, `shiping`, `bugs`, and `log in` mapped to their correct labels (13 rows).
- **Text cleaned:** HTML tags and `&nbsp;` removed (6 rows).
- **Dates:** 9 `DD/MM/YYYY` dates converted to ISO. This assumes day-first, which the unambiguous dates in the file support. The date isn't used by the model.
- **Minutes:** 4 implausible values (two `99999` sentinels, two negatives) blanked.

I did not change any labels beyond formatting. Some look wrong, and they would be worth a human check. For example, T0049 "The invoice for May shows the wrong amount" is labeled `bug`, and T0090 "The parcel … was left in the rain" is labeled `billing`.

**Caveats:**
- The test set is only 49 tickets, so the true accuracy could plausibly sit a few points either side of 94%.
- The tickets are highly templated, which makes this an easy task.
- The three misses are a `bug`-labeled invoice ticket predicted as `billing`, a `legal` ticket predicted as `shipping`, and a Spanish `shipping` ticket predicted as `legal`. The Spanish miss probably reflects how few non-English examples there are.