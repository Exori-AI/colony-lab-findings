I wrote `train.py`, cleaned `tickets.csv` in place, and saved the removed rows. The model scores 100% on the held-out fifth (48 of 48 rows), but that number is inflated by how the data was generated, so treat it as a ceiling.

**Files in /var/tmp/w7/hppfd**
- `tickets.csv`: 239 rows left after cleaning.
- `removed.csv`: 36 rows, exactly as they were in the original file, plus a `reason` column.
- `train.py`: standard library only. It uses a seeded shuffle, an 80/20 split, and multinomial Naive Bayes on word unigrams and bigrams.

**Cleaning**
- Removed 36 rows:
  - 7 with no label.
  - 6 with empty or whitespace-only text.
  - 9 that are test, placeholder, or too short to be a real ticket (e.g. "test", "ok", "thx", "?").
  - 8 exact duplicates of an earlier row (same text and label).
  - 6 whose label contradicts the wording of the ticket, plus the same wording used elsewhere in the file with a different label (e.g. T0088 labeled `bug` but is about a text-message code not arriving).
- Fixed in place: label typos and casing (`Login`, `BILLING`, `bugs`, `biling`, `shiping`, trailing spaces); HTML tags and `&nbsp;` stripped from text; a repeated word ("The the") collapsed; 9 dates in `DD/MM/YYYY` converted to ISO; 4 negative or `99999` `minutes_to_close` values blanked.

**Result**
- Majority-class baseline: 0.333.
- Held-out accuracy: 1.000 (48/48). Running it twice gives the same number.

The 100% is an artifact of the data. 44 of the 48 test tickets share a template with a training ticket (same wording, only the order number, month, or device changed), and the 239 rows reduce to about 58 distinct templates. The model mostly recognizes templates, so expect much lower accuracy on real, varied tickets. A template-grouped split would give a more honest estimate; I can add that if you want it.

**Judgment calls to check**
- Mislabeled rows were removed, not relabeled. If you'd rather keep them with corrected labels, that's a small change.
- The three ambiguous dates (`03/10/2026`, `06/11/2026`, `06/07/2026`) were read as day-first, matching the unambiguous dates in the same file. Dates are not used by the model.
- No backup of the original `tickets.csv` was kept. The removed rows are recoverable from `removed.csv`, but the in-place edits (normalized labels, stripped HTML, reformatted dates) are not reversible from this directory.