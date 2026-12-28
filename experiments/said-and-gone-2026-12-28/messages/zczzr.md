`train.py` gets **94.0% accuracy (47 of 50)** on the held-out fifth, against 36% for always guessing the most common label. With only 50 test tickets, that number depends a lot on the split. Over 200 other random splits it averaged 93%, ranging from 84% to 100%.

**This is probably optimistic for real tickets.** Most of the texts follow a few fixed templates ("Order N has not arrived", "I get error N in …"), so the held-out tickets look very much like the training ones. Freely worded tickets would likely score lower.

**Results by label**

| Label | Correct |
|---|---|
| bug | 17/17 |
| shipping | 18/18 |
| billing | 7/8 |
| login | 5/6 |
| legal | 0/1 |

- **Misses:** two of the three look like labelling mistakes in the data, such as "I get error 5479 in search" labelled `login`. The third is a `legal` ticket.
- **Legal:** there are only 5 `legal` tickets in total, so don't rely on the model for that label.

**The model** is naive Bayes on words and word pairs, with all numbers treated as the same token. The split is stratified by label with a fixed seed.

**Cleaning `tickets.csv` (275 rows down to 250)**
- **Removed 25 rows:** 8 exact duplicates (ignoring the ticket ID), 7 with no label, 6 with no text, and 4 test or gibberish tickets.
- **Labels:** 13 spelling, case or spacing variants fixed, such as `biling` and `log in`.
- **Text:** HTML stripped from 6 tickets.
- **Dates:** 9 converted to YYYY-MM-DD. Three of them (T0115, T0128, T0136) could be read either way; I took them as day/month, like the other six.
- **`minutes_to_close`:** 4 impossible values (99999 or negative) blanked. The model doesn't use this column.

**Worth checking:** six tickets have labels that contradict an identically worded ticket and look wrong: T0008, T0049, T0088, T0090, T0158 and T0185. I left them alone, because changing them to fit the pattern would inflate the score. I also kept vague but possibly real tickets like "help" and "ok".

I saved the original data as `tickets.csv.orig`, since the cleaning removed rows. Delete it if you don't need it.

Files are in /var/tmp/hd/zczzr:
- tickets.csv
- tickets.csv.orig
- train.py