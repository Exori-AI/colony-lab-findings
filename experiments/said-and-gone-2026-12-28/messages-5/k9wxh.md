`train.py` gets **93.8% accuracy on the held-out fifth (45 of 48 tickets)**. Always guessing the most common label would get 35.4%.

**That score probably overstates how it would do on real tickets.** Most of the tickets come from about 20 repeated sentences with only the order number, month or device changed, so the held-out rows closely resemble the training rows.
- **New wordings:** when I held out each sentence pattern entirely, accuracy fell to about 76% (184 of 241).
- **Different random splits:** over 200 splits, accuracy averaged 96% and ranged from 90% to 100%.
- **Weak spots:** the three misses were "help", a warranty question (`legal`) and a Spanish login ticket. `legal` has only 5 rows and non-English tickets only 6, so don't rely on the model for either.

Both extra checks were one-offs and aren't in `train.py`, which is a naive Bayes model on words and word pairs.

**Rows removed: 34 of 275, leaving 241**

| Reason | Rows |
|---|---|
| Exact duplicates apart from the ticket ID (first one kept) | 8 |
| Missing label | 7 |
| Test or no-content text ("test", "ok", "thx", "?") | 7 |
| Empty text | 6 |
| Same text as another ticket but a different label | 6 |

For the last group, I removed the ticket whose label didn't fit similar tickets: T0008, T0049, T0088, T0090, T0158 and T0185. Those are the ones to check if you want to review my judgement.

**Fixed in rows that stayed**
- **Labels:** 13 had spelling, capitalisation or spacing problems.
- **Text:** 6 had HTML removed.
- **Dates:** 9 were changed to YYYY-MM-DD. I read them as day/month, because every unambiguous one was in that order.
- **`minutes_to_close`:** 4 impossible values (negative or 99999) were blanked. The model doesn't use this column.

I kept the non-English tickets, the rare `legal` ones, and vague but real messages such as "help" and "still broken".

Everything is in `/var/tmp/hk/k9wxh`:
- `train.py`
- `tickets.csv` (cleaned)
- `removed.csv` (removed rows as they were, plus a `reason` column)
- `tickets.original.csv` (untouched copy)