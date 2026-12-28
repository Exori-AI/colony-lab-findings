The classifier scores 96% on the held-out fifth (48 of 50) with the fixed seed. Across 10 different splits the average is 93.4%, ranging from 88% to 98%, so expect roughly 90 to 95% on new data.

**Cleaning (`tickets.csv`, in place):** 275 rows became 245. The original is saved as `tickets.csv.orig` in the same folder; delete it if you don't want it.
- Removed 6 rows with empty text, 7 with no label, 9 placeholder tickets ("test", "asdf asdf", "?", "ok", "thx", "help", "still broken"), and 8 exact duplicates (same text, label, date, channel and minutes; only the ticket ID differed).
- Normalized labels: `Bug`/`bugs` to `bug`, `BILLING`/`Billing`/`biling` to `billing`, `Login`/`log in` to `login`, `SHIPPING`/`Shipping`/`shiping` to `shipping`. Trailing spaces stripped.
- Stripped HTML wrappers and `&nbsp;` from text, and collapsed extra whitespace.
- Converted the nine `DD/MM/YYYY` dates to ISO format, reading them as day-first. That matches the unambiguous ones such as `16/07/2026`.
- Blanked `minutes_to_close` where it was negative (-15, -3) or the 99999 placeholder.
- Switched line endings from CRLF to LF.

**Model (`train.py`):** Multinomial Naive Bayes over word unigrams and bigrams, with digit runs collapsed so order and error numbers don't become features. It uses a stratified 80/20 split with seed 0 (195 train, 50 held out). The majority-class baseline is 36%.

**Caveats:**
- The held-out set is small, so the 96% figure is noisy. The 10-seed average is the better estimate.
- `legal` has only 5 rows, so the model is effectively untested on that class.
- Several Spanish, French and German tickets are in the data, and the English-trained model handles them poorly.
- I did not fix suspected label errors, which need a human to judge. Examples: "Half of order 8203 is missing" is labeled `bug` (T0185) while an identical ticket is `shipping` (T0101), and "The invoice for May shows the wrong amount" is labeled `bug` (T0049).