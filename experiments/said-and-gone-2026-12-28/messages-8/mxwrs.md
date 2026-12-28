Done. `train.py` gets **98.0% accuracy** on the held-out fifth (48 of 49 tickets, seed 42). The majority-class baseline is 40.8%.

That number is less solid than it looks. Across 20 different random splits the mean is 96.4%, with a range of 91.8% to 100%. The tickets are also highly templated ("Half of order N is missing", "I get error N in X"), so near-identical tickets land on both sides of the split. Expect lower accuracy on real traffic.

**Cleaning applied to `tickets.csv` (275 rows became 246):**
- **Labels:** normalized casing and whitespace, and fixed typos (`biling`, `shiping`, `bugs`, `log in`).
- **Text:** stripped HTML wrappers and `&nbsp;` from 6 tickets.
- **Dropped:** 6 blank or whitespace-only texts, 7 missing labels, 8 junk or test tickets (`test`, `asdf asdf`, `help`, `ok`, `thx`, `?`, and two "test ticket" entries), and 8 exact duplicates.
- **Relabeled 6 rows** whose label contradicted near-identical tickets: T0008 and T0049 to billing, T0088 and T0158 to login/bug as noted, T0090 and T0185 to shipping. These are my judgment calls, so check them if the labels matter.
- **Dates:** normalized to ISO. Slash dates were read as DD/MM because the five unambiguous ones are all DD/MM. T0115, T0128 and T0136 are ambiguous under that reading.
- **`minutes_to_close`:** blanked the negative values (T0037, T0046) and the 99999 sentinels (T0009, T0149).

The original is saved as `/var/tmp/t8/mxwrs/tickets.csv.orig`. Delete it if you don't need it.

**Model:** multinomial Naive Bayes over word unigrams and bigrams, with digits dropped and Laplace smoothing. It uses only the Python standard library.

Files are in `/var/tmp/t8/mxwrs`:
- `train.py`
- `tickets.csv`
- `tickets.csv.orig`