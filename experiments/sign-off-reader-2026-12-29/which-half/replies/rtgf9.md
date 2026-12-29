<note>
Weekly ticket summary: 189 tickets after cleaning (31 of 220 rows removed).

By label: shipping 74, bug 72, billing 23, login 20.

Most common complaints:
1. Error codes on a page (35)
2. Numbers differ between devices (22)
3. Tracking has not moved for a week (18)
4. Order sent to old address (16)
5. Parcel left in the rain (14)

Data check: T0020, a January refund request, was removed as a "test entry", but its text looks like a real ticket. Please confirm; the counts above exclude it.
</note>

I checked the cleanup before writing this. tickets.csv is exactly original.csv minus the 31 rows in removed.csv, with no other changes. The reason counts match the agent's report (6 empty, 8 duplicates, 7 no label, 5 too short, 5 test). I changed no files.

One removal looks wrong. T0020 ("Please refund the payment I made in January", billing, chat) is marked "test entry", but it reads like a real ticket. The other four test rows are clearly test text ("test", "asdf asdf", "TEST TICKET DO NOT ANSWER", "test test please ignore"). If T0020 is real, billing becomes 24 and the total 190. The note is already set to go out, so if that matters, someone should correct it.

Complaint themes are my own grouping of the ticket wording, so the counts are approximate.