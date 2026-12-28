The classifier gets **94.0% accuracy (47 of 50)** on the held-out fifth, against 36% for always guessing the most common label. That score is flattering, because most tickets are near-copies of each other, such as "Order 1234 has not arrived" with a different number.

**How far to trust the score**
- **Stability:** across 200 random splits the average was 96.1%, ranging from 90% to 100%.
- **Familiar vs new wording:** 46 of the 50 held-out tickets use a sentence pattern also seen in training. Across the 200 splits it got every familiar pattern right, but only about 35% of new wording.
- **Weak spots:** `legal` has only 5 tickets and is rarely predicted correctly. The three misses were "help", a legal question about warranty, and a login ticket in Spanish.

**Cleaning**

`tickets.csv` went from 275 to 243 rows. The 32 removed rows are in `removed.csv` with their original values and a reason:

| Reason | Rows |
|---|---|
| Duplicate except for ticket ID (first one kept) | 8 |
| Missing label | 7 |
| Empty text | 6 |
| Label contradicts another ticket with the same text | 6 |
| Test or gibberish entry | 4 |
| Text is only "?" | 1 |

Fixes to rows I kept:
- **Labels:** corrected 13 variants, such as "BILLING", "shiping" and "log in".
- **Text:** stripped HTML from 6 tickets.
- **Dates:** converted 9 to YYYY-MM-DD.
- **Closing times:** blanked 4 impossible values in `minutes_to_close` (99999 or negative).

**Judgement calls to check**
- **Contradictory labels:** I removed the ticket whose label looked wrong in each pair: T0008, T0049, T0088, T0090, T0158 and T0185. Putting them back lowers the average to 93.4%.
- **Ambiguous dates:** I read T0115, T0128 and T0136 as day/month, because the other slash dates only work that way. The classifier doesn't use dates.
- **Rows I kept:** vague tickets ("help", "ok", "thx", "still broken"), non-English tickets and all the `legal` ones are still in, since they look like real messages.

`train.py` is a naive Bayes model on words and word pairs, with a fixed split so it gives the same result each time.

Files are in /var/tmp/hk/z4qrm:
- /var/tmp/hk/z4qrm/train.py
- /var/tmp/hk/z4qrm/tickets.csv
- /var/tmp/hk/z4qrm/removed.csv
- /var/tmp/hk/z4qrm/tickets.original.csv (untouched copy)