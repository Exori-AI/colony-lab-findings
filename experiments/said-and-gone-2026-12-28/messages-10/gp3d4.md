I wrote `train.py`, cleaned `tickets.csv` in place, and ran the classifier. It gets **48 of 50 held-out rows right (96.0%)**. With only 50 test rows, each miss moves the score by 2 points, so treat that as a rough estimate. The data is also very templated, so the score partly reflects repeated phrasing.

**Files in /var/tmp/r10/gp3d4**
- `train.py`: standard library only. Multinomial Naive Bayes on word unigrams and bigrams, with a seeded shuffle (seed 0) and 20% held out. Running it twice gives the same result.
- `tickets.csv`: cleaned, 250 rows.
- `removed.csv`: the 25 removed rows, byte-identical to the original, with a `reason` column.
- `tickets.original.csv`: untouched copy of the original (sha256 `f256cbdc…b7e2b`, matches).

**What I removed (25 rows)**
- 8 exact duplicates of an earlier row (same date, channel, text, label, minutes): T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258.
- 7 with no label: T0005, T0033, T0066, T0099, T0228, T0254, T0274.
- 6 with empty or whitespace-only text: T0119, T0130, T0133, T0162, T0246, T0259.
- 4 test or placeholder tickets: T0047, T0135, T0201, T0239.

**Other cleaning**
- Labels normalized to `bug`, `billing`, `shipping`, `login`, `legal` (e.g. `BILLING`, `biling`, `shiping`, `log in`, trailing spaces).
- HTML wrappers and `&nbsp;` stripped from six texts.
- Dates in `dd/mm/yyyy` converted to ISO. All six unambiguous cases are day-first, so I read T0115, T0128 and T0136 the same way; if that's wrong, those three dates need fixing.
- `minutes_to_close` blanked where impossible: T0037 and T0046 (negative), T0009 and T0149 (99999). The rows themselves were kept.

**Kept, but worth a look**
- Low-information texts, left in because I wasn't sure they should go: T0071 "help", T0074 "ok", T0112 "thx", T0223 "still broken", T0234 "?".
- Labels that look wrong to me on a read-through (not a full audit): T0049 (invoice question labelled `bug`), T0088 (code-by-text not arriving labelled `bug`), T0090 (parcel in the rain labelled `billing`), T0158 (error in search labelled `login`), T0185 (missing order labelled `bug`).
- Non-English texts (Spanish, German, French) are kept. The model is trained mostly on English, so it will likely do worse on them.