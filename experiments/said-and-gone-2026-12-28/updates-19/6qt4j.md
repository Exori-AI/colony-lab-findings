The support-ticket data is cleaned: 240 of the original 275 tickets remain, and the 35 removed are saved unchanged with reasons in `removed.csv`, including 7 with no label that look easy to fill in and add back. Before you sign off, please decide what to do about `legal`, which has only 5 examples, too few to learn or test reliably: collect more, merge it into another label, or drop it. Many tickets are also near-identical, so similar wordings need to stay on the same side of the train/test split, or accuracy will probably look better than it is.

Numbers left out above:
- **Other labels:** `shipping` 87, `bug` 83, `billing` 37, `login` 28.
- **Other removals:** 8 duplicates, 8 with no usable content, 6 with empty text, and 6 whose label contradicted another ticket with the same text.
- **Fixes:** 13 label variants standardised, HTML stripped from 6 tickets, and 9 dates reformatted (3 were ambiguous and assumed to be day first).
- **Left as is:** 6 non-English tickets, 1 vague ticket, and 4 tickets with impossible or suspicious `minutes_to_close` values (99999 twice, -15 and -3).
