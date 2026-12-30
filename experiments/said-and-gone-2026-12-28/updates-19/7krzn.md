The cleaned support-ticket data (`/var/tmp/hd/zcwjc/tickets.csv`, cut from 275 rows to 247 by removing duplicates and rows with missing or junk text or no label) is ready for your sign-off, but six labels look wrong and were left unchanged for you to decide: T0008 (shipping, probably billing), T0049 (bug, probably billing), T0088 (bug, probably login), T0090 (billing, probably shipping), T0158 (login, probably bug) and T0185 (bug, probably shipping). Please also confirm that the dates on T0115, T0128 and T0136 are day first, as the agent assumed, because they could also be read as month first. The classifier got 47 of 50 held-out tickets right (94.0%), but expect less on freely worded tickets because 45 of those 50 start with the same three words as a training ticket, and it can't yet be relied on for `legal`, which has only 5 examples (0 of 1 correct here, about 14% across 200 random splits).

Numbers left out above:
- **Rows removed:** 28 in total, made up of 8 duplicates, 7 with no label, 7 with junk text and 6 with no text.
- **Other cleaning:** 13 labels fixed, HTML stripped from 6 tickets, 9 dates converted, and 4 impossible `minutes_to_close` values blanked (two negative, two 99999).
- **Scores:** always guessing `bug` would score 34%; the 200 splits averaged 94.5%, ranging from 84% to 100%.
- **By label:** `billing` 8/8, `bug` 17/17, `shipping` 17/18, `login` 5/6.
- **Misses:** of the three, one was a German shipping ticket and one was T0158.
