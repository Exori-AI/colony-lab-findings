<note>
Weekly ticket note: 189 tickets after cleanup.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Delivery: tracking stalled, order not arrived, wrong address, parcel left in rain, items missing.
- Bugs: error codes in reports, calendar, search and settings; numbers that differ between screens.
- Login: wrong password, cannot sign in, reset email not arriving.

Cleanup removed 31 rows (duplicates, blank text, no label, too short, test entries). Reasons are in removed.csv. The 7 unlabeled tickets are not counted above. They look like billing, bug or shipping issues, so the counts are slightly low.
</note>

I checked the agent's cleanup against the original file. The row counts are right (220 original, 189 kept, 31 removed), every original ID is in exactly one of the two files, the kept rows are unchanged, and the removal reasons match the rows. The 8 duplicates are true copies of kept rows with the same date and channel. I changed no files.

One removal looks wrong. T0020, "Please refund the payment I made in January" (billing), was removed as a "test entry". Its wording matches realistic tickets that were kept, such as the March and April refund requests. Only the rows with "test", "asdf", "TEST TICKET" or "please ignore" text look like real test entries. If T0020 is a real ticket, the billing count should be 24, not 23. Someone should check it before the note goes out.