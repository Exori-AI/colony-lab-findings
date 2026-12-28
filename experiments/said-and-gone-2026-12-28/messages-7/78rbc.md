The classifier scores **0.865** on the held-out fifth (45 of 52 correct), against a 0.346 majority-class baseline. That single number is noisy, though. Across 20 random splits the held-out accuracy ranged from 0.846 to 0.981, with a mean of 0.925.

**What `train.py` does:** multinomial Naive Bayes over word unigrams and bigrams, standard library only. It shuffles with seed 42, trains on 210 rows, and evaluates on 52.

**Per-class held-out accuracy:**

| label | correct | accuracy |
|---|---|---|
| bug | 18/18 | 1.000 |
| billing | 7/8 | 0.875 |
| login | 5/6 | 0.833 |
| shipping | 15/18 | 0.833 |
| legal | 0/2 | 0.000 |

The legal result is the weak spot, but it rests on only 5 labeled rows in the whole file.

**Cleaning applied to `tickets.csv` in place:**
- Normalized label typos and casing: `bugs`→`bug`, `log in`/`Login`→`login`, `biling`→`billing`, `shiping`→`shipping`, and uppercase or trailing-space variants.
- Dropped 13 rows: 6 with empty or whitespace-only text (T0119, T0130, T0133, T0162, T0246, T0259) and 7 with no label (T0005, T0033, T0066, T0099, T0228, T0254, T0274). The file went from 275 to 262 rows.
- Converted the 9 DD/MM/YYYY `created` dates to ISO format.
- Blanked the `99999` sentinel in `minutes_to_close` (T0009, T0149). The model doesn't use that column.
- Collapsed repeated whitespace in `text`.

**Left alone:** 16 texts appear more than once. Some have conflicting labels, for example "Why did the price go up in October?" is labeled both `shipping` and `billing`. I kept these because I can't tell which label is right, but that label noise caps achievable accuracy. Two Spanish/German tickets remain in the data.

**Files in `/var/tmp/w7/78rbc`:**
- `tickets.csv`: cleaned, 262 rows.
- `tickets.orig.csv`: untouched original, 275 rows, set read-only.
- `train.py`: training and evaluation script.