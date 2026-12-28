`train.py` runs and reports **92.2% held-out accuracy** (47 of 51 correct) with the default seed. That is well above the 35.3% majority-class baseline.

That single number is noisy. Across 10 different splits the accuracy ranges from 84.3% to 94.1%, with a mean of 90.8%. A fair summary is roughly 91%, plus or minus 3 to 4 points.

**What I changed in `tickets.csv`** (254 rows left, down from 275):
- **Labels:** normalized casing and whitespace, and fixed typos (`log in`, `bugs`, `biling`, `shiping`).
- **Dropped 13 rows** with a blank label or blank text, since they can't be used for supervised training.
- **Dropped 8 duplicate rows** that matched another row on every field except `ticket_id`.
- **Blanked `minutes_to_close`** where it was `99999` or negative (4 values). This field isn't used by the classifier, so I kept those rows.
- Trimmed whitespace in 3 texts.

**Files in `/var/tmp/w7/cv3c6`:**
- `tickets_original.csv`: untouched copy of the original data.
- `tickets.csv`: cleaned in place.
- `train.py`: standard-library multinomial Naive Bayes on word unigrams and bigrams. It uses a seeded, label-stratified 80/20 split.

**Caveats:**
- The `legal` class has only 5 examples, so the model is effectively unable to learn it. Its accuracy is not meaningful.
- Six texts still appear with conflicting labels (for example, "Why did the price go up in October?" is labeled both `shipping` and `billing`). I kept them, which puts a ceiling on achievable accuracy.
- Many texts are near-templates that repeat across rows. Some held-out rows likely have near-identical training rows, so the score may be optimistic for truly new tickets.