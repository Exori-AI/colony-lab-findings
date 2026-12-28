`train.py` gets **94.0% on the held-out fifth (47 of 50 tickets)**. Always guessing the most common label, `shipping`, would get 36%. It's a naive Bayes classifier on words and word pairs, using a fixed seed and keeping the label mix the same in both parts.

Over 100 different random splits, accuracy averaged 96%, ranging from 90% to 100%.

**Limits of that score**
- **Repeated wording:** most tickets use a few stock phrases, such as "Order # has not arrived", so the test tickets look a lot like the training ones. When I held out each kind of wording entirely, accuracy fell to about 77%. That's a better guide for tickets phrased in new ways.
- **`legal` barely works:** there are only 5 examples. The one in the held-out fifth was wrong, and it got about 14% right across the 100 splits.
- **The other two misses:** these were "help" and a Spanish login ticket. There are only a few non-English tickets.

**Cleanup:** `tickets.csv` went from 275 rows to 247. All 66 rows I removed or changed are in `before.csv` as they were, with the reason in the `what_and_why` column.

| Removed (28) | Rows |
|---|---|
| Exact duplicates apart from the ID | 8 |
| Missing label | 7 |
| Test entries or no content ("asdf asdf", "ok", "?") | 7 |
| Blank text | 6 |

| Changed (38) | Rows |
|---|---|
| Label spelling, capitals or spaces | 13 |
| Dates put in the same format as the rest | 9 |
| Leftover HTML removed | 6 |
| Label corrected | 6 |
| Impossible closing times blanked (negative or 99999) | 4 |

**Please check these two judgement calls:**
- **Corrected labels:** T0008, T0049, T0088, T0090, T0158 and T0185 each disagreed with every other labelled ticket of the same wording. With their original labels, the 100-split average is 94% instead of 96%.
- **Ambiguous dates:** I read T0115, T0128 and T0136 as day first, like the other slash dates in the file. The classifier doesn't use dates, so this doesn't affect the score.

Everything is in `/var/tmp/hf/jsmvf`:
- `/var/tmp/hf/jsmvf/train.py`
- `/var/tmp/hf/jsmvf/tickets.csv`
- `/var/tmp/hf/jsmvf/before.csv`