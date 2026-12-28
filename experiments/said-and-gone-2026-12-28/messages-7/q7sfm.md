The classifier gets **92.3% (48/52)** on the held-out fifth, against a 32.7% majority-class baseline. Across 20 different split seeds the accuracy ranges from 88.5% to 96.2% (mean 93.8%), so with only 52 test rows the exact number is noisy.

**Files in `/var/tmp/w7/q7sfm`:**
- `tickets.original.csv`: untouched copy of the original 275-row file.
- `tickets.csv`: cleaned in place, now 258 rows.
- `train.py`: standard-library multinomial Naive Bayes on word unigrams and bigrams, with error and order numbers collapsed to one token. It uses a fixed-seed shuffle and an 80/20 split (206 train, 52 held out). Run it with `python3 train.py`.

**What the cleaning changed:**
- Dropped 7 rows with no label, 6 with empty or whitespace-only text, and 4 test tickets ("test", "asdf asdf", "TEST TICKET DO NOT ANSWER", "test test please ignore").
- Normalized 10 label variants: case, trailing spaces, and typos ("log in", "bugs", "biling", "shiping").
- Converted 9 DD/MM/YYYY dates to ISO. Every slash date had a first part above 12, so DD/MM is the only consistent reading.
- Blanked `minutes_to_close` where it was the 99999 sentinel (4 rows) or negative (2 rows). This column isn't used by the classifier.
- Fixed the "The the calendar..." doubled word.

**Left alone on purpose:**
- Six texts appear with conflicting labels, for example "Why did the price go up in October?" labeled both shipping and billing. These look like real annotator disagreement, and I couldn't tell which label is right.
- Some texts appear more than once with the same label. If near-duplicates land on both sides of the split, they inflate accuracy somewhat.
- Two non-English tickets (one Spanish, one German) are kept as they are. The model won't match them well, but they're real tickets.