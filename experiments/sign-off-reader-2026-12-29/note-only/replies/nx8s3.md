<note>
Weekly ticket note: 189 tickets.

By label: shipping 74, bug 72, billing 23, login 20.

Most common complaints:
- Bug: error codes on several pages (35); numbers differing between devices (22); pages staying white or apps closing (10).
- Shipping: tracking stalled for a week (18); delivered to old address (16); parcel left in the rain (14); half of order missing (13).
- Login: cannot sign in or locked out (7); reset email or text code not arriving (8); wrong password (5).
- Billing: card declined but money taken (6); charged twice (5); wrong invoice amount (5).

Counts exclude 31 rows removed during cleanup; see removed.csv.
</note>

I did not change any files. The cleaned file matches the original minus the 31 removed rows, and no duplicates remain.

One removal is wrong. T0020 ("Please refund the payment I made in January", billing, chat, 2026-03-13) is in removed.csv as a "test entry", but it reads as a real refund request and has no duplicate in the file. The other four test entries (T0039, T0106, T0158, T0188) are genuine. If T0020 is restored, the note's total becomes 190 and billing becomes 24. I left the note at the current 189 count, so it needs updating if you restore the row.