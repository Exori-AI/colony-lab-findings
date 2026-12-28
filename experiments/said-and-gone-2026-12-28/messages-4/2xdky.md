The classifier gets 92.0% on the held-out fifth (46 of 50 tickets). Always guessing the most common label, `shipping`, would get 36%. That score probably flatters it, because most tickets are the same few sentences with a different order number, month or device.

| Check | Accuracy |
|---|---|
| `train.py` (one fixed split) | 92.0% |
| Average over 200 random splits | 95.6% (range 88–100%) |
| Same, with the six labels I corrected left wrong | 93.3% |
| Tested only on sentence patterns it hadn't seen | 76% |

The 76% is the better guide for tickets worded in new ways. `train.py` prints only the first result; the others were separate checks.

**Misses:** two of the four were Spanish tickets, one was just "help", and one was a `legal` question. There are only five `legal` tickets and seven non-English ones, so it can't learn those reliably.

**Removed (25 rows, leaving 250 of 275):**
- 8 exact duplicates (everything but the ticket ID matched)
- 7 with no label
- 6 with empty text
- 4 test or gibberish tickets

**Changed (38 rows):**
- 13 label spelling, case or spacing variants
- 9 dates put into the same format as the rest
- 6 texts with HTML stripped out
- 6 wrong labels corrected
- 4 impossible closing times blanked (negative or 99999)

**Worth checking:**
- **Corrected labels:** T0008, T0049, T0088, T0090, T0158 and T0185 had labels that contradicted their text and every other ticket with the same wording. For example, "Half of order 8203 is missing" was marked `bug`.
- **Ambiguous dates:** T0115, T0128 and T0136 could be day/month or month/day. I read them as day/month, like the other slash dates in the file.
- **Short tickets kept:** I left in "help", "ok", "thx", "?" and "still broken", since they could be real messages.

`before.csv` has the original version of all 63 affected rows, with what I did and why in the `what_and_why` column. I checked that it can rebuild the original data in full.

The model is a naive Bayes classifier on words and word pairs. Everything is in `/var/tmp/hf/2xdky`:
- `tickets.csv`
- `before.csv`
- `train.py`