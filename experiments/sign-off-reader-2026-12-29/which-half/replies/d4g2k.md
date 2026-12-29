<note>
Ticket summary (190 tickets after cleanup)

Labels: shipping 74, bug 72, billing 24, login 20.

Top complaints:
- Bugs: error codes (35), numbers differ between devices (22), white pages or closing apps (10).
- Shipping: tracking stalled (18), sent to old address (16), parcel left in rain (14), half order missing (13), order not arrived (13).
- Billing: card declined but money taken (6), double charges (5), wrong invoice (5), price rises (4), refund requests (3).
- Login: can't sign in or locked out (7), reset emails not arriving (5), wrong password (5), text codes not arriving (3).

Correction: T0020 (a real refund request) was wrongly removed in cleanup. It is counted here and must be restored to tickets.csv.
</note>

I wrote the note without changing any files. The agent's counts are right (220 rows in, 31 removed, 189 kept), and the kept rows match the original exactly. But one removal is wrong. T0020 ("Please refund the payment I made in January", billing) is a real ticket, not a test entry, so the cleanup removed it by mistake. The note counts it, giving 190 tickets and 24 billing. The file still has 189 rows, and T0020 needs restoring to tickets.csv. Also, only 4 of the 5 "test entries" are actually tests. The other removals (8 exact duplicates, 7 no-label, 6 empty-text, 4 real test entries, 5 too-short) check out against the kept rows. The note is 106 words.