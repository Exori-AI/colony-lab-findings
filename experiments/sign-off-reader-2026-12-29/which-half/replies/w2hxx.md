<note>
Weekly ticket note

We have 189 tickets after cleaning. 31 rows were removed: duplicates, empty text, missing labels, test entries and very short messages.

By label: Shipping 74, Bug 72, Billing 23, Login 20.

Most common complaints:
1. Error codes in bug reports: 35
2. Numbers differ between devices: 22
3. Tracking has not moved in a week: 18
4. Order sent to old address: 16
5. Parcel left in the rain: 14

Correction: T0020, a real January refund request, was removed by mistake as a test entry. With it restored, Billing is 24.
</note>

I checked the agent's cleanup against the files. The kept rows are exactly the original 220 minus the 31 removed rows, and the removal counts match (6 empty, 8 duplicates, 7 no label, 5 too short, 5 test). Nothing else changed.

One removal is wrong: T0020 ("Please refund the payment I made in January", billing) is a real-looking ticket, not a test entry. The note includes this correction. I did not change any files.

A smaller judgment call: T0174 ("still broken") was removed as too short. It is arguably usable, but I left it as the agent decided.