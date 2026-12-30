The support-ticket data is cleaned and, by the data agent's report (I couldn't open the file to check it), went from 275 rows to 239, each with unique text and one of five labels; the original is saved as a backup. Before you sign off, please decide what to do about `legal`, which has only 5 examples, too few to learn or evaluate reliably (collect more, merge it or drop it), and whether to restore 13 of the 36 removed rows, which had missing or apparently wrong labels but whose correct labels look obvious from the wording. Many tickets also share near-identical wording, so a random train/test split will probably give an over-optimistic score.

Numbers left out (none changed):
- **Other label counts:** shipping 87, bug 82, billing 37, login 28.
- **Fixes:** 13 labels corrected, HTML stripped from 6 texts.
- **Removed rows by reason:** 6 blank, 9 test or contentless, 8 duplicates, 7 unlabelled, 6 apparently mislabelled (the last two make up the 13 above).
- **Repeated wording:** 42 "I get error N in …" rows, given as an example.
- **Left as is, in columns the classifier doesn't use:** 9 `created` dates in DD/MM/YYYY format and 4 implausible `minutes_to_close` values (99999 or negative).
- **Ticket IDs:** the individual IDs of the removed rows are in the agent's message.
