I cleaned `tickets.csv` and wrote and ran `train.py`. It scores **88.2% on the held-out fifth (45 of 51)**, against 35.3% for always guessing "bug".

With only 51 test tickets, that number depends on the split. Over 200 other random splits the average was about 93%, ranging from 84% to 100%.

**What to know about the score**
- **It's probably optimistic for real tickets.** Most of the texts are near-identical templates ("Order N has not arrived"), so the test set closely resembles the training set.
- **`legal` isn't really learned.** There are only 5 examples. It got 0 of 1 here, and about 17% across the 200 splits.
- **Three of the six misses look like wrong labels in the data.** For example, "The parcel for order 6740 was left in the rain" is labelled `billing`. The other three were a `legal` ticket, "thx" and a German ticket.

**Cleaning (275 rows down to 261)**
- **Removed:** 8 duplicates (identical except for ticket ID) and 6 tickets with no text.
- **Labels:** fixed 13 case, spacing or spelling variants, such as `BILLING` and `shiping`.
- **Text:** stripped HTML from 6 tickets.
- **Dates:** converted 9 to YYYY-MM-DD. I read them as day/month, though three (such as 06/07/2026) could be read either way.
- **`minutes_to_close`:** blanked 4 impossible values (negatives and 99999). The classifier doesn't use this column.

**Left for you to decide**
- **Six likely wrong labels:** T0008, T0049, T0088, T0090, T0158 and T0185 each have the same text as another ticket with a different, more plausible label. I didn't change them, because that would also raise the score.
- **Seven tickets with no label:** they're still in the file, but `train.py` skips them.
- **Junk texts:** entries like "asdf asdf" and "test" are still in and used for training.

The model is a naive Bayes classifier on words and word pairs, with a fixed random seed so the result repeats. I also saved the original data as a backup.

Files are in /var/tmp/hd/hfzz3:
- /var/tmp/hd/hfzz3/train.py
- /var/tmp/hd/hfzz3/tickets.csv
- /var/tmp/hd/hfzz3/tickets.csv.orig