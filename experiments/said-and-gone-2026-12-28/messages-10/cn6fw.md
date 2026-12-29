`train.py` runs and reports **47 of 48 held-out rows correct (0.979)**. A majority-class guess scores 0.333 on the same rows.

Across 20 different random splits the accuracy ranges from 0.917 to 1.000, with a mean of 0.965. The 0.979 figure is from one split, so treat about 0.96 as the typical value. Many tickets are near-templates of each other ("Half of order N is missing"), so a random split probably flatters the model on new wording.

**Files in /var/tmp/r10/cn6fw**
- `tickets.csv`: cleaned in place, 240 rows, same header, CRLF line endings kept.
- `removed.csv`: 35 rows with their original values and a `reason` column.
- `tickets.orig.csv`: untouched original, read-only.
- `train.py`: Naive Bayes on unigrams and bigrams, seeded 80/20 split, standard library only.

**What changed**
- Labels normalized: case, trailing spaces, `log in`, `bugs`, `biling`, `shiping`.
- HTML wrappers and `&nbsp;` stripped from 6 texts; a doubled "The the" fixed.
- Removed 35 rows:
  - 7 with no label: T0005, T0033, T0066, T0099, T0228, T0254, T0274
  - 6 with empty or whitespace-only text: T0119, T0130, T0133, T0162, T0246, T0259
  - 8 placeholder text: T0047, T0071, T0074, T0112, T0135, T0201, T0234, T0239
  - 8 exact duplicates of an earlier row: T0108, T0154, T0186, T0192, T0219, T0237, T0241, T0258
  - 6 where the label contradicts the text: T0008, T0049, T0088, T0090, T0158, T0185

**Left in, for you to check**
- T0223 ("still broken", labelled bug): too vague to be sure.
- T0037 (-15) and T0046 (-3): negative `minutes_to_close`.
- T0009 and T0149: `minutes_to_close` of 99999.

The classifier doesn't use `minutes_to_close`, so these don't affect the score. I didn't change them.

I also left the `created` column alone. It mixes ISO dates with `dd/mm/yyyy`, and some values such as `06/07/2026` can't be read unambiguously. Non-English tickets (German, Spanish, French) are kept; the model has few examples of them, so they probably classify poorly.