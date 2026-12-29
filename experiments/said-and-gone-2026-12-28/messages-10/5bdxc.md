The classifier gets 46 of 49 held-out tickets right (0.939), against 0.388 for always guessing the most common label (shipping). The test set is small, so the true accuracy could plausibly sit a few points either way.

Files in `/var/tmp/r10/5bdxc`:
- `train.py`: standard-library Naive Bayes on word tokens. It uses a seeded 80/20 split and prints the held-out accuracy, the baseline, and the misclassified test rows.
- `tickets.csv`: cleaned in place, 245 rows.
- `removed.csv`: the 30 removed rows as originally written, with a `removal_reason` column.
- `tickets.orig.csv`: byte-identical copy of the original.

**What I removed (30 rows):**
- 7 rows with no label.
- 6 rows with empty or whitespace-only text.
- 9 placeholder rows such as "test", "ok", "?", "asdf asdf".
- 8 exact duplicates of earlier rows (same date, channel, text, label, minutes). Only the first copy was kept.

**What I changed in kept rows (23 values):**
- Labels: normalised case and whitespace, and fixed typos and variants (`BILLING`, `Login`, `bugs`, `log in`, `biling`, `shiping`, trailing spaces).
- Text: stripped `<p>` tags and `&nbsp;` from 6 rows.
- `minutes_to_close`: blanked the impossible values (-15, -3) and the 99999 placeholder (2 rows).

**Left alone:**
- Some `created` dates are DD/MM/YYYY, and a few are ambiguous (e.g. `03/10/2026`). The model doesn't use dates, so I didn't convert them.
- Label noise: for example, T0049 is "The invoice for May shows the wrong amount" labelled `bug`, and T0090 is a "left in the rain" parcel ticket labelled `billing`. I flagged these rather than deleting them, since that needs a judgement call.
- Six non-English tickets (German, Spanish, French) were kept, but the English-only vocabulary handles them poorly.

**Caveats:**
- Only 5 `legal` examples exist, so that class is barely learnable.
- The 3 misses were: the mislabelled "invoice for May" ticket, a `legal` ticket predicted as `shipping`, and a Spanish shipping ticket predicted as `login`.
- The tickets are highly templated, so near-identical texts may fall on both sides of the split, which could make the 0.939 optimistic.