I wrote `train.py`, cleaned `tickets.csv` in place, and ran the trainer. On the held-out fifth it gets 45 of 46 right, 0.978 accuracy. Predicting the most common label every time scores 0.370.

Files in `/var/tmp/r10/cfvtq`:
- `tickets.csv`: cleaned, 234 rows.
- `removed.csv`: the 41 removed rows, original values unchanged, with a `reason` column.
- `tickets.original.csv`: byte-identical copy of the original (verified with `cmp`).
- `train.py`: standard library only. Multinomial Naive Bayes on word unigrams and bigrams, with digit runs collapsed to one token. It uses a stratified 80/20 split with a fixed seed.

**What was removed (41 rows):**
- 7 with no label
- 6 with blank text
- 4 test or placeholder tickets ("test", "asdf asdf", "TEST TICKET DO NOT ANSWER", "test test please ignore")
- 4 with no usable content ("ok", "thx", "help", "?")
- 8 exact duplicates, keeping the first copy
- 12 rows where identical text carries two different labels

**Other fixes, rows kept:**
- Labels normalized: case and whitespace, plus the typos `bugs`, `log in`, `biling`, `shiping`.
- HTML tags and `&nbsp;` stripped from 6 ticket texts.
- 9 `DD/MM/YYYY` dates converted to ISO. Three of them (`03/10`, `06/11`, `06/07`) are ambiguous; I read them as day-first to match the other slash dates in the file.
- Impossible `minutes_to_close` values (-15, -3, 99999 twice) blanked. Those rows stay, since the model doesn't use that column.

**Judgment calls to check:**
- For the 12 conflicting-label rows I dropped every copy rather than guess the right label. The only pair where one label looks clearly right is "I get error 5479 in search" (labeled bug and login). If you want any of them back, they're in `removed.csv`.
- I kept non-English tickets (Spanish, German, French), so the model will do poorly on those until it has seen similar text.
- I did not audit labels beyond the conflicts. A few rows still look mislabeled to me, for example "Half of order 1183 is missing" is fine but "I was charged twice for..." labeled `shipping` would be wrong if it exists. I did not fix those.

**How much to trust 0.978:** the held-out set is 46 rows and the text is highly templated, so the number is noisy. Across 20 different split seeds, accuracy ranged from 0.935 to 0.978 (mean 0.964). The one miss in the default split was "still broken", which is labeled bug and was predicted shipping.