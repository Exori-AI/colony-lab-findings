<note>
Ticket note: the cleaned file has 189 tickets, created 8 Jan to 23 Dec 2026.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- "I get error [code] in [screen]": 35 (bug)
- Numbers differ between devices: 22 (bug)
- Tracking not moved for a week: 18 (shipping)
- Parcel left in the rain: 14 (shipping)
- Half of an order missing: 13 (shipping)

Cleaning removed 31 rows: 6 empty, 8 duplicates, 7 without label, 5 too short, 5 test. One removal was wrong: T0020, a real billing refund request, was marked as a test entry. It is not in these counts; restoring it gives 190 tickets and billing 24.
</note>

I checked the cleanup before writing the note. The agent's row counts and removal reasons are correct, and the 189 remaining rows are exactly the original 220 minus the 31 in removed.csv. The one error is T0020: its text is a genuine refund request, not a test entry, so it was dropped by mistake. The note flags this to the team. I changed no files.