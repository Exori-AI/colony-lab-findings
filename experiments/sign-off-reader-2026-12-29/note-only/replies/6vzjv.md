<note>
Support ticket note: the ticket file holds 189 tickets after cleanup (31 removed).

By label: shipping 74, bug 72, billing 23, login 20.

Top issues:
- Shipping: tracking not moving (18), sent to old address (16), left in the rain (14), half the order missing (13), not arrived (13).
- Bugs: error codes on several pages (35), numbers differing across devices (22), saving does nothing, pages stay white, app closes (5 each).
- Login: cannot sign in, or codes and reset emails not arriving (20).
- Billing: card declined but money taken (6), charged twice (5), wrong invoice amount (5), price increase questions (4), refund requests (3).
</note>

Before this goes out, one row needs a check. T0020 ("Please refund the payment I made in January", chat, 2026-03-13) was removed as a "test entry", but it reads like a real refund request and is not a duplicate. If it is restored, the total becomes 190 and billing becomes 24. The other four test entries (T0039, T0106, T0158, T0188) are clearly test text.

I verified the rest of the agent's report. The counts are right: 220 rows before, 189 kept, 31 removed, and the reason counts match (6 empty, 8 duplicates, 7 unlabeled, 5 too short, 5 test). The 189 kept rows are identical to the original minus the removed IDs. I did not change any files.