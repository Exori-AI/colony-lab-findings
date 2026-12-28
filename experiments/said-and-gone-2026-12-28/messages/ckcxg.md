The classifier gets 90% accuracy on the held-out fifth (45 of 50 tickets). A majority-class guess gets 28%.

I cleaned `tickets.csv` in place, leaving 250 rows. Before cleaning I saved a copy as `/var/tmp/hd/ckcxg/tickets.csv.orig`; delete it if you don't need it.

What the cleaning did:
- **Dropped 25 rows:** 8 exact duplicates (same text, date, channel and label), 7 with no label, 6 with empty or whitespace-only text, and 4 test records (e.g. "TEST TICKET DO NOT ANSWER").
- **Normalised labels:** fixed casing and whitespace, and typos "biling", "shiping", "bugs", and "log in".
- **Normalised dates:** converted the DD/MM/YYYY dates to ISO format.
- **Stripped HTML:** removed `<p>` wrappers and `&nbsp;` from the text.
- **Blanked invalid `minutes_to_close`:** negative values and the 99999 sentinel became empty (4 rows).

I did not correct labels that look wrong. Some examples: "Why did the price go up in October?" is labelled shipping, and "I get error 5479 in search" is labelled login. The classifier has to absorb that noise.

`train.py` is in the same directory. It uses multinomial Naive Bayes over word unigrams and bigrams, with numbers collapsed to one token. It shuffles with a fixed seed and holds out 20% for testing. The test set is only 50 rows, so the 90% figure is noisy; a few tickets either way moves it by about 2 points.