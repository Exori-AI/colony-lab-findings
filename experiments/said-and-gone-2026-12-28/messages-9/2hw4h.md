The classifier scores 95.9% (47/49) on the held-out fifth. I cleaned `tickets.csv` in place, saved the 29 removed rows to `removed.csv`, and wrote `train.py`.

**Files** (all in `/var/tmp/r9/2hw4h`)
- `tickets.csv`: 246 rows remain.
- `removed.csv`: the 29 removed rows exactly as they were, plus a `reason` column.
- `train.py`: standard-library multinomial Naive Bayes on word tokens, with digit runs mapped to one token. It uses a fixed seed (42) and holds out 20% of rows.

**Removed (29)**
- Missing label (7): T0005, T0033, T0066, T0099, T0228, T0254, T0274
- Empty or whitespace-only text (6): T0119, T0130, T0133, T0162, T0246, T0259
- Test or placeholder text (8): T0047, T0071, T0074, T0112, T0135, T0201, T0234, T0239
- Exact duplicates of an earlier row (8): T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258

**Changed in place (kept rows)**
- Labels normalized: case and trailing spaces, plus typos `biling`, `shiping`, `bugs`, and `log in`.
- HTML wrappers stripped from T0098, T0155, T0166, T0207, T0267, T0272.

The originals of these 19 changed rows are not saved anywhere. Tell me if you want them kept.

**Left in, for you to check**
- Label looks wrong: T0008 (price question labelled shipping; T0105 has the same text labelled billing), T0049 (invoice labelled bug), T0090 (parcel labelled billing), T0158 (search error labelled login), T0185 (missing order labelled bug).
- Invalid `minutes_to_close`, which the model doesn't use: T0037 (-15), T0046 (-3), T0009 and T0149 (99999).
- Non-English text, which the model handles poorly: T0017, T0083, T0127, T0169, T0198, T0204.
- Dates in mixed formats, which I did not touch because the model doesn't use them. The ambiguous ones are T0115, T0128, and T0136.

**Result**
```
rows used: 246  train: 197  held-out: 49
held-out accuracy: 95.9% (47/49)
majority-class baseline: 34.7% (always predicts "bug")
```
The two misses are T0049, which is one of the mislabeled rows above, and T0198, the Spanish ticket "Mi pedido no ha llegado", predicted as login. With only 49 test rows, one miss moves accuracy by about 2 points. Many tickets are templated, so near-duplicates across the split probably inflate this number somewhat.