<note>
Weekly ticket note (189 tickets after cleanup)

Tickets by label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- App error codes (35, bug)
- Numbers differ between devices (22, bug)
- Tracking has not moved in a week (18, shipping)
- Parcel left in the rain (14, shipping)
- Half of an order missing (13, shipping)

Cleanup: 31 rows were removed for duplicates, empty text, no label, too short, or test entries. Correction: T0020 ("Please refund the payment I made in January") is a real billing ticket and was removed by mistake. It should be restored, which makes billing 24 and the total 190.
</note>

I checked the agent's cleanup against the files. The counts are right: 220 rows became 189, the 31 removed rows match their stated reasons, and the kept rows are unchanged. The exception is T0020, which was wrongly removed as a test entry. I did not change any files.