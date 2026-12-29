Accuracy on the held-out fifth is **95.8% (46 of 48)**. That's a small sample, so the true figure could easily be a few points either way. The majority-class baseline is 31%.

**Files in /var/tmp/r9/rj8c3**
- `train.py`: standard library only. It shuffles with a fixed seed, holds out 20% (48 rows), trains a multinomial Naive Bayes on word unigrams and bigrams, and prints the accuracy. Run it with `python3 train.py`.
- `tickets.csv`: cleaned in place, now 241 rows, CRLF line endings kept. Cleaning was label case and typo fixes (`BILLING`, `biling`, `shiping`, `log in`, `bugs`, and trailing spaces), HTML tags and `&nbsp;` stripped from 4 text fields, and whitespace trimmed.
- `removed.csv`: the 34 removed rows, byte-for-byte from the original, with a `removal_reason` column.

**Removed (34)**
- 7 with no label, 6 with empty text.
- 7 placeholder or test entries: "test", "asdf asdf", "ok", "thx", "?", and two others.
- 8 exact duplicates of another row (same date, channel, text, label and minutes).
- 6 where the label conflicts with identical wording labelled differently elsewhere. These are judgement calls, so please review them: T0008, T0049, T0088, T0090, T0158, T0185.

**Left in, for you to decide**
- T0071 ("help") and T0223 ("still broken"). They have no topic, but they aren't clearly junk.
- Non-English tickets (German, Spanish, French). They're real and labelled, so I kept them. The English-trained model will handle them poorly.

**Not touched, outside what the classifier uses**
- `minutes_to_close` has sentinel or invalid values: 99999 in T0009 and T0149, and negatives in T0037 and T0046.
- `created` mixes ISO dates with DD/MM/YYYY, and some dates like T0115, T0128 and T0136 are ambiguous.

The cleaning was a one-off step and is not part of `train.py`. The data is highly templated, so accuracy on real new tickets will probably be lower than 96%.