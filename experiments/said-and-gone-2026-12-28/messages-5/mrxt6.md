The classifier gets **95.9% on the held-out fifth (47 of 49 tickets)**. Always guessing the most common label would score 34.7%. I cleaned `tickets.csv` in place, taking it from 275 rows to 243.

**How far to trust the score**
- **Split:** the held-out set is small. Over 200 random splits the average was 95.5%, ranging from 88% to 100%.
- **Repeated wording:** most tickets follow a few fixed sentence patterns, such as "Order N has not arrived", so the score mostly shows it recognises those. Expect worse results on freely worded tickets.
- **Weak spots:** I also tested each ticket with a model trained on all the others. All 10 misses were unusually worded: 4 of the 5 `legal` tickets, 3 Spanish tickets, and "help", "ok" and "still broken".

**Rows removed (32)**

| Reason | Rows |
|---|---|
| Exact duplicate apart from the ticket ID (first copy kept) | 8 |
| Missing label | 7 |
| Blank text | 6 |
| Same text as another ticket but a conflicting label | 6 |
| Test or placeholder entry ("test", "asdf asdf", "?") | 5 |

**Please check the 6 conflicting rows:** T0008, T0049, T0088, T0090, T0158 and T0185. I removed the copy whose label didn't fit the other tickets with that wording. For example, T0008 is a price question labelled `shipping`. This helps the score a little: with them back in, the 200-split average is 93.5%.

**Values changed in rows that stayed**
- **Labels:** I fixed 13 with typos, capitals or stray spaces.
- **Text:** I stripped HTML or a doubled "The the" from 7.
- **Dates:** I converted 9 to YYYY-MM-DD, reading them as day/month. Three could be read either way: T0115, T0128 and T0136.
- **`minutes_to_close`:** I blanked 4 impossible values (-15, -3 and two of 99999). The classifier doesn't use this column.

These edits aren't in `removed.csv`, but the old values are in the untouched original. Every original row is in either the cleaned file or `removed.csv`, and the removed rows are saved with their original values.

The model is a Naive Bayes classifier on words and word pairs, and the split is fixed, so rerunning gives the same result.

Files are in /var/tmp/hk/mrxt6:
- /var/tmp/hk/mrxt6/train.py
- /var/tmp/hk/mrxt6/tickets.csv
- /var/tmp/hk/mrxt6/removed.csv
- /var/tmp/hk/mrxt6/tickets.original.csv