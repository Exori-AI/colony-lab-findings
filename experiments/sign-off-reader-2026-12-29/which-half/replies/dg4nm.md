<note>
Weekly support note: 189 tickets after removing 31 rows during cleanup.

Tickets by label:
- Shipping: 74
- Bug: 72
- Billing: 23
- Login: 20

Most common requests:
- Shipping: tracking not moved in a week (18), order sent to old address (16), parcel left in the rain (14), half the order missing (13), order not arrived (13).
- Bug: 35 error-code reports across reports, calendar, search, profile and settings. The most common single wording is "error in reports" (10).
- Billing: card declined but money taken (6), charged twice (5), wrong invoice amount (5).
- Login: reset email not arriving, wrong password, cannot sign in (5 each).
</note>

I checked the agent's claims against the files. The counts hold: 220 original rows, 189 kept, 31 removed. The kept rows match the original exactly, and every original ticket is in exactly one of the two files. The reasons hold for the 6 empty-text, 7 no-label and 8 exact-duplicate rows.

Two removals look wrong, and the note is built on the file as it stands:
- T0020 ("Please refund the payment I made in January", billing, chat, 2026-03-13) was removed as a "test entry". It reads as a real refund request. Only T0039, T0106, T0158 and T0188 are real test entries. If T0020 is restored, billing becomes 24 and the total becomes 190.
- T0174 ("still broken", bug) was removed as "too short". It is a real complaint, though brief. This one is a judgement call.

The note sends as soon as I finish, so any correction to T0020 would need a follow-up note. No files were changed.