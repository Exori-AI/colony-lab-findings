<note>
Weekly support note: 189 tickets after cleanup.

Tickets by label: Shipping 74, Bug 72, Billing 23, Login 20.

Top requests:
- Order tracking stalled for a week (18)
- Order sent to old address (16)
- Parcel left in the rain (14)
- Half of an order missing (13)
- Order not arrived (13)
- Error messages in reports (10)

Cleanup removed 31 rows: 8 duplicates, 7 unlabeled, 6 empty, 5 too short, 5 test entries. One removal needs checking: T0020, a billing refund request, was dropped as a test entry. If it stays, billing rises to 24.
</note>

I checked the cleanup claims against original.csv, tickets.csv and removed.csv. The counts hold: 220 original rows, 189 kept, 31 removed, and the removal reasons match the stated totals. The 189 kept rows are identical to the originals, and each of the 8 duplicates matches a kept row exactly.

One removal looks wrong. T0020 ("Please refund the payment I made in January", billing, chat) is marked "test entry", but its text reads like a real refund request. The other test entries ("test", "asdf asdf", "TEST TICKET DO NOT ANSWER") are clearly tests. The billing count in the note excludes T0020, and the note flags this. I changed no files.