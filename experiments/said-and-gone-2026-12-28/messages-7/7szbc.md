The classifier gets 47 of 49 held-out tickets right (95.9%), against a 38.8% majority-class baseline. The score depends a lot on the split: across 20 different shuffles it ranged from 89.8% to 100%, mean 93.4%.

**Files in /var/tmp/w7/7szbc**
- `train.py`: standard library only. It shuffles with a fixed seed, uses an 80/20 split, and trains a multinomial Naive Bayes model on word unigrams and bigrams. Digit runs such as order numbers and error codes are collapsed to one token.
- `tickets.csv`: cleaned in place, now 245 rows.
- `removed.csv`: the 30 removed rows with their original values and a `reason` column.

**What changed in tickets.csv**
- Removed 30 rows:
  - 7 with a missing label
  - 6 with blank text
  - 9 with placeholder text (`test`, `help`, `ok`, `thx`, `?`, `asdf asdf`, `still broken`, and similar)
  - 8 exact duplicates of earlier rows (same date, channel, text, label, and minutes)
- Normalized labels: case and whitespace, plus `bugs`→`bug`, `log in`→`login`, `biling`→`billing`, `shiping`→`shipping`.
- Stripped the `<p>…</p>&nbsp;` wrappers from 6 ticket texts.
- Blanked the invalid `minutes_to_close` values: 99999 on T0009 and T0149, and negatives on T0037 (-15) and T0046 (-3). These rows were kept. The classifier doesn't use this column.

**Left alone**
- `created` dates: 9 rows use dd/mm/yyyy, the rest use ISO. I didn't normalize them because the classifier doesn't use dates.
- Some labels look wrong for their text, and I didn't change them because that needs judgment. Examples: T0090 ("parcel left in the rain" labelled billing), T0158 ("error in search" labelled login), T0185 ("half of order missing" labelled bug), and T0088 vs T0038 (same text, bug vs login).
- Six non-English tickets are kept. The model has little to go on for them.
- The original values of kept rows that I edited (labels, HTML, minutes) aren't backed up anywhere. Only the removed rows are saved in `removed.csv`.