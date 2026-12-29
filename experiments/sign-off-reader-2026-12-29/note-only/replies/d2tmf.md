I checked the cleaned file against the original. The agent's counts are right and nothing else changed, but one removal looks wrong.

<note>
Weekly support note

The ticket file holds 189 tickets after removing 31 entries (empty, duplicate, unlabelled, test, or too short).

Tickets by label:
- Shipping: 74
- Bug: 72
- Billing: 23
- Login: 20

Top complaints:
- Shipping: order not arrived or tracking stalled (31); sent to old address (16); parcel left in the rain (14).
- Bug: error codes on various pages (35); numbers differing between devices (22).
- Billing: card declined but money taken (6); charged twice (5); wrong invoice amount (5).
- Login: password rejected, cannot sign in, reset email not arriving (5 each).
</note>

Checks on the files, nothing changed:
- The counts add up: 220 original rows, 189 kept, 31 in removed.csv, no overlap. Each kept row is identical to its original.
- T0020 ("Please refund the payment I made in January", billing, chat) was removed as a "test entry", but it reads as a real ticket and has no test markers. It is not a duplicate of any kept row. If it is restored, billing becomes 24 and the total 190. The note uses the current file, so it should be corrected if T0020 goes back in.
- The tickets span January to December 2026, not one week, so the note says "the ticket file" rather than "this week."