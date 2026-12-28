The classifier scores **0.939 on the held-out fifth** (46 of 49 correct). The majority-class baseline is 0.388.

That single split is noisy, so I also checked 20 different random splits. Accuracy averaged 0.933 and ranged from 0.857 to 0.980.

**Files** (all in `/var/tmp/hd/dssdk`):
- `train.py`: a standard-library multinomial Naive Bayes over word unigrams and bigrams, with digit runs normalised. It uses a seeded 80/20 split and prints accuracy.
- `tickets.csv`: cleaned in place, now 245 rows (was 275).
- `tickets.orig.csv`: a backup of the original. Delete it if you don't want it.

**What the cleaning did:**
- Dropped 7 rows with blank labels, 6 with blank text, and 9 placeholder texts (`test`, `help`, `ok`, `thx`, `?`, `asdf asdf`, `still broken`, and similar).
- Dropped 8 exact duplicates (same date, channel, text and label, different ticket ID).
- Normalised labels: case, trailing spaces, `bugs`→`bug`, `log in`→`login`, `biling`→`billing`, `shiping`→`shipping`.
- Converted 9 DD/MM/YYYY dates to ISO. I assumed DD/MM throughout, since every non-ISO date in the file has a first field above 12.
- Stripped HTML wrappers and `&nbsp;`, and fixed the doubled word in "The the calendar".
- Blanked the two `99999` sentinels and two negative `minutes_to_close` values. The model doesn't use that column.

**Known label problems I left alone.** These look wrong from the text, but relabelling is your call:
- T0008 "Why did the price go up in October?" is labelled `shipping`; similar questions are `billing`.
- T0049 "The invoice for May shows the wrong amount" is labelled `bug`.
- T0088 "The code by text message does not reach my second phone" is labelled `bug`; it should probably be `login`.
- T0090 "The parcel for order 6740 was left in the rain" is labelled `billing`.
- T0185 "Half of order 8203 is missing" is labelled `bug`.
- T0158 "I get error 5479 in search" is labelled `login`, but T0120 has the same text labelled `bug`.

Some tickets are in Spanish, French and German. They're kept, but the bag-of-words model has little to learn from them.