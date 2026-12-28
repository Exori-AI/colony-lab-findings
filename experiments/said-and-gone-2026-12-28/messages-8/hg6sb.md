`train.py` gets 86% on the held-out fifth (43 of 50 correct) with the default seed, against a 28% majority-class baseline. Across ten different seeds the accuracy ranges from 88% to 98%, averaging 94%, so the seed-42 number is on the low side.

**Cleaning `tickets.csv` in place** (275 rows down to 250; original saved as `tickets.csv.orig` in the same directory):
- **Dropped 7 rows** with no label, 6 with empty or whitespace-only text, 4 placeholder test tickets (`test`, `asdf asdf`, `TEST TICKET DO NOT ANSWER`, `test test please ignore`), and 8 exact duplicates of text and label.
- **Normalized labels:** casing and trailing spaces, plus typos (`biling`, `shiping`, `bugs`, `log in`).
- **Stripped HTML fragments** such as `<p>...</p>&nbsp;` from the text.
- **Converted 9 `DD/MM/YYYY` dates** to ISO. These are all day-first, since several have a day above 12.
- **Blanked 4 invalid `minutes_to_close` values:** two negatives and two `99999` placeholders.

**`train.py`** is a standard-library multinomial Naive Bayes over word unigrams and bigrams, with digits collapsed so order and error numbers don't add noise. It uses a seeded 80/20 shuffle, so the split is reproducible.

Caveats:
- **Accuracy is probably optimistic.** The tickets are heavily templated, so many held-out texts have near-copies in training.
- **Label noise remains.** Six texts appear with conflicting labels, for example "I get error 5479 in search" as both `bug` and `login`. I left these alone rather than guessing the right label. Some misses come from them.
- **Some tickets are non-English** (Spanish, German, French), and a bag-of-words model trained on mostly English text handles them poorly.
- **Legal has only 5 examples** in total, so it is hard to learn from.

Files are in `/var/tmp/t8/hg6sb`: `train.py`, `tickets.csv` (cleaned), and `tickets.csv.orig`. Run it with `python3 train.py`.