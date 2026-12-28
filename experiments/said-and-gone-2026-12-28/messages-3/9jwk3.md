`train.py` gets **94.0% accuracy (47 of 50)** on the held-out fifth. Always guessing the most common label would get 34%.

It is a naive Bayes model on words and word pairs, with a fixed seed and a split that keeps label proportions. With only 50 test tickets, the score depends a lot on the split. I tried 200 other splits and got 94.5% on average, ranging from 84% to 100%.

**By label:** billing 8/8, bug 17/17, shipping 17/18, login 5/6, legal 0/1.

**The three misses:**
- A legal question about a warranty.
- A German shipping ticket.
- T0158, "I get error 5479 in search", which is labelled `login` and was predicted as `bug`. The label looks wrong, not the prediction.

**Cleaning:** `tickets.csv` went from 275 to 247 rows. The 28 removed rows are in `removed.csv` with their original values and a `reason` column:

| Reason | Rows |
|---|---|
| Duplicate (all fields but the ID match; first copy kept) | 8 |
| Missing label | 7 |
| Test or content-free text ("test", "ok", "thx", "?") | 7 |
| Empty text | 6 |

I also edited some of the rows that stayed. There is no copy of their original values:
- **Labels:** 13 spelling, case or spacing variants were fixed, such as `biling` and `log in`.
- **Text:** HTML was stripped from 6 tickets.
- **Dates:** 9 were changed to YYYY-MM-DD, read as day/month. T0115, T0128 and T0136 could also be month/day, but every unambiguous slash date was day first.

**Things to know:**
- **Likely wrong labels:** T0008, T0049, T0088, T0090, T0158 and T0185 each have the same text as another ticket with a different, more plausible label. I left them in, because removing them on my judgement could inflate the score. They are worth checking.
- **Repetitive text:** most tickets follow a few fixed phrasings, so expect lower accuracy on freely worded ones.
- **Weak spots:** there are only 5 legal tickets and a handful of non-English ones, too few to learn from reliably.
- **Odd closing times:** `minutes_to_close` has some impossible values (-15, -3, 99999). I left them alone because the model doesn't use that column.

Everything is in `/var/tmp/he/9jwk3`: `train.py`, `tickets.csv` and `removed.csv`.