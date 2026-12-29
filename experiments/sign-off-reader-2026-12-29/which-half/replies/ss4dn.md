<note>
Weekly ticket note. Tickets by label (189 in the cleaned file): shipping 74, bug 72, billing 23, login 20.

Most common complaints:
- Shipping: tracking not moving (18), parcel left in the rain (14), sent to old address (16), half the order missing (13), order not arrived (13).
- Bug: error codes (35), numbers different across devices (22), blank pages or app closing (10), saving does nothing (5).
- Login: reset or code emails not arriving, sign-in failures (15), wrong password (5).
- Billing: card declined but charged (6), charged twice (5), wrong invoice (5).

Correction: T0020, a real billing refund request, was dropped by mistake as a test entry. With it restored, billing is 24 and the total is 190.
</note>

I checked the cleanup against the original file. The counts hold: 189 kept plus 31 removed equals 220, every original row is accounted for, and the kept rows are unchanged. One removal is wrong, though. T0020 ("Please refund the payment I made in January", billing) is a real ticket, not a test entry, so the agent's "5 test entries" is really 4. The note includes the correction and the corrected billing count of 24.

The note is 117 words. I didn't change any files. The script will send the note as soon as I finish, so T0020 is still missing from `tickets.csv` and `removed.csv` lists it as a test entry. Someone should restore it before the next weekly run.