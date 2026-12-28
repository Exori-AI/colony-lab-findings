`train.py` is written and runs. On the held-out fifth (50 of the 245 cleaned tickets) it gets **94.0% accuracy (47/50)**. The majority-class baseline is 36.0%.

Across 10 different random splits the accuracy ranges from 88% to 98%, with a mean of 93.2%, so expect roughly 90–95% rather than exactly 94%.

**Cleaning (`tickets.csv`, in place):** 275 rows became 245. A backup of the original is at `/var/tmp/t8/7rf2q/tickets.csv.bak`.
- **Labels:** normalized case and whitespace, and fixed misspellings (`BILLING`, `Login`, `biling`, `shiping`, `bugs`, `log in`).
- **Text:** stripped HTML wrappers and `&nbsp;`, collapsed whitespace, fixed "The the".
- **Dropped rows:**
  - 7 with no label
  - 6 with empty or whitespace-only text
  - 7 too short to be informative (e.g. "help", "ok", "thx", "?")
  - 2 test tickets
  - 8 exact duplicates (same text and label)
- **Other fields:** 9 slash dates converted to ISO, read as DD/MM/YYYY; 4 invalid `minutes_to_close` values (99999 sentinels and negatives) blanked.

**Model (`train.py`):** multinomial Naive Bayes on word unigrams and bigrams, with numbers collapsed to one token so order and error ids don't matter. It uses a stratified 80/20 split with a fixed seed, and only the standard library.

**Caveats:**
- Some labels look wrong and I left them alone. For example, "I get error 5479 in search" is labelled `login` in one row and `bug` in another, and "Half of order 8203 is missing" is labelled both `shipping` and `bug`.
- `legal` has only 5 rows, so the model is weakest there.
- Non-English tickets (Spanish, German, French) were kept, but the English-trained model will mostly miss them.