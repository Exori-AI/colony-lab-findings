I checked the agent's report against the files. The counts reconcile, but one removal is wrong, and I've put that in the note.

<note>
Weekly ticket note (189 labelled tickets, after cleaning)

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: tracking not moving (18), order sent to old address (16), parcel left in rain (14), half of order missing (13), order not arrived (13).
- Bugs: "I get error [number]" in reports, calendar, search, profile or settings (35 tickets).

Cleaning: 31 of 220 rows removed (8 exact duplicates, 7 without a label, 6 blank, 5 too short, 5 test entries). One removal was wrong: T0020, a real billing refund request, was marked as a test. Restoring it makes billing 24 and the total 190.
</note>

I changed no files. The removed rows reconcile exactly with the original, and the 189 kept rows are unchanged. The eight "exact duplicates" match their kept twins on every field. The five "test entry" removals are correct except T0020, which is a real refund request in `/var/tmp/ws/db35r/removed.csv`. The agent should restore that row to `/var/tmp/ws/db35r/tickets.csv`, or the note's counts should be corrected to 190 and billing 24. The note is 101 words.