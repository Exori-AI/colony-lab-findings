<note>
Weekly support note: 189 tickets after cleaning.

Labels: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: tracking stuck for a week (18), parcel sent to an old address (16), parcel left in the rain (14).
- Bug: error codes (35), numbers differing across devices (22).
- Login: can't sign in (12), reset or text codes never arrive (8).
- Billing: card declined but money taken (6), charged twice (5), wrong invoice amount (5).

Cleaning removed 31 rows; removed.csv lists each with its reason. T0020, a real-looking billing refund request, was removed as a test entry, so billing may be one short.
</note>

I checked the cleaner's claims against the files and they hold: 220 original rows, 189 kept, 31 removed. The reason counts match (6 empty, 8 duplicates, 7 no label, 5 too short, 5 test). Every kept row is identical to the original, and no ticket ID is duplicated. I changed no files.

One thing to know: T0020 ("Please refund the payment I made in January", billing, chat) is marked "test entry" but reads like a real request. The note flags this, so the team can decide whether to restore it. The "still broken" row (T0174) was removed as too short even though it is longer than "help" and "thx", which were also removed. I left that alone.