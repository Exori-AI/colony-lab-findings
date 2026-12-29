**Weekly ticket note (draft, 189 tickets)**

Scope: all tickets dated 1 Jan to 23 Dec 2026, not just this week.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: late, missing, or misdirected parcels (all 74 shipping tickets).
- Bugs: error codes (35) and numbers that differ between devices (22).
- Login: wrong password and reset emails or codes not arriving (20).

Cleaning: 31 rows removed (duplicates, blank, unlabelled, short, test). Two removals are under review: T0020 and T0174. Seven unlabelled rows were removed, so label counts may undercount.

---

**Findings from checking the agent's work**

- The counts reconcile. The 220 original rows split exactly into 189 kept and 31 removed, with no overlaps or duplicate IDs. The reason counts match the agent's message.
- All 8 "exact duplicate" removals have a full matching row that was kept.
- T0020 is doubtful. Its text is "Please refund the payment I made in January", a plausible real billing request, and it was marked as a test entry. If it is restored, billing becomes 24 and the total 190.
- T0174 ("still broken", bug, 106 minutes to close) was removed as too short. It may be a real report. If restored, bugs become 73.
- The other four test entries ("test", "asdf asdf", "TEST TICKET DO NOT ANSWER", "test test please ignore") look right.
- The file covers the whole year, not one week, so the note's "weekly" framing needs checking.

No files were changed. The note is about 110 words.