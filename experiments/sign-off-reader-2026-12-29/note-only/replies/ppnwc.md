<note>
Weekly ticket note: 189 tickets after cleanup (31 removed, see removed.csv).

Tickets by label: shipping 74, bug 72, billing 23, login 20.

Shipping: tracking stuck for a week (18), order sent to an old address (16), parcel left in the rain (14), half of an order missing (13), order not arrived (13).

Bugs: error codes in reports, calendar, search, profile or settings (35), numbers differing between devices (22), saving does nothing (5), pages stay white or app closes (10).

Billing: card declined but money taken (6), charged twice (5), wrong invoice amount (5), price rises (4), refund requests (3).

Login: reset email or text code never arrives (8), password reported wrong or cannot sign in (12).
</note>

I checked the cleanup against original.csv and the counts hold: 220 original rows = 189 kept + 31 removed. The kept rows are identical to the originals, and each of the 8 "exact duplicates" matches a kept row. I changed no files.

Two removals to review before the note goes out:
- **T0020** ("Please refund the payment I made in January", billing) was removed as a "test entry". It reads like a real customer ticket, so it was probably removed in error. Adding it back would make billing 24 and the total 190.
- **T0174** ("still broken", bug) was removed as "too short". It is arguably usable, but this is a judgment call.