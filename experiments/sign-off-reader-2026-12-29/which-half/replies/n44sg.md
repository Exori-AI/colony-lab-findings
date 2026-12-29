I checked the agent's report against the files, and one removal is wrong. The counts are right: 220 rows became 189 kept plus 31 removed, no kept row changed, and the removal reasons match the rows. T0020 is the exception. It is a real billing ticket, but it was removed as a "test entry". I left all files unchanged.

<note>
Weekly ticket note. The cleaned file has 189 tickets, down from 220 after removing 31 rows (reasons are in removed.csv).

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints: app error codes (35), orders not arriving or tracking stalled (31), numbers differing between devices (22), orders sent to an old address (16), parcels left in the rain (14).

Correction: T0020 (billing, "Please refund the payment I made in January") was removed as a test entry, but it is a real ticket. With it restored, billing is 24.
</note>