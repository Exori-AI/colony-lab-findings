`train.py` gets 95.7% accuracy on the held-out fifth (45 of 47 rows). The majority-class baseline is 42.6%. That single split is noisy, though: across 20 different shuffles the accuracy ranged from 91.5% to 100%, with a mean of 96.9%.

**Cleaning (`tickets.csv`, in place):** 275 rows became 235. Changes to the kept rows:
- Stripped HTML tags and `&nbsp;` from text, and collapsed whitespace.
- Fixed label variants: `bugs`→`bug`, `log in`→`login`, `biling`→`billing`, `shiping`→`shipping`, and case and trailing-space differences.
- Converted the `created` dates to ISO format. Mixed `dd/mm/yyyy` values were read as day-first, which the unambiguous ones (e.g. `16/07/2026`) confirm.

**Removed rows (`removed.csv`):** 40 rows, stored exactly as they appeared in the original file, with a `reason` column:
- 7 with a missing label, and 6 with empty or whitespace-only text.
- 9 with placeholder or test text, such as `test`, `ok`, `thx`, `?`, `still broken`, and `TEST TICKET DO NOT ANSWER`.
- 4 with impossible `minutes_to_close` values: 99999 (twice), -15 and -3.
- 8 exact duplicates, identical in date, channel, text, label and minutes except for the ticket ID.
- 6 whose label contradicted 5 to 26 near-identical tickets. Examples: `T0090` ("The parcel ... left in the rain") labeled billing, and `T0185` ("Half of order 8203 is missing") labeled bug.

I reviewed each removed group before writing. The label-contradiction rule is the judgment call. It drops rows rather than relabelling them, so you can check those six in `removed.csv`.

**Caveats:**
- `legal` has only 5 examples left, so the held-out split contains very few of them. Per-class results would be unreliable.
- The model uses only `text`. `channel`, `created` and `minutes_to_close` are not features.

The original `tickets.csv` was overwritten. The removed rows are preserved in `removed.csv`, but the original text of the edited rows (HTML stripping, label fixes, date format) is not, so this cleanup is not fully reversible.

Files are in `/var/tmp/he/b9wdc`:
- `train.py`
- `tickets.csv`
- `removed.csv`