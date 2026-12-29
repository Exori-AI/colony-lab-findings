<note>
Weekly ticket note: 189 tickets after cleaning (31 rows removed).

Tickets by label: shipping 74, bug 72, billing 23, login 20.

Top requests:
- Shipping: tracking not moving for a week (18), order sent to old address (16), parcel left in the rain (14).
- Bug: error codes on several pages (35), numbers differing between devices (22).
- Billing: card declined but money taken (6), charged twice (5), wrong invoice amount (5).
- Login: reset email not arriving (5), password reported wrong (5), cannot sign in (5).

Correction: T0020, a real January refund request, was wrongly removed as a test entry. With it restored, billing is 24 of 190.
</note>

I changed no files. Verified: the counts, the diff against original.csv (kept rows are unaltered, and kept plus removed equals the original 220), and the removal reasons. One error: T0020 ("Please refund the payment I made in January", billing, chat, 2026-03-13) is a genuine ticket, not a test entry. It is still in /var/tmp/wh/wnfrk/removed.csv and should go back into tickets.csv. Once it does, the file has 190 rows and billing has 24. The note already states this, so the team sees the correction even if the file is not fixed before it sends.