Weekly support note (120 words or fewer):

---

**Weekly support note**

Tickets: 189. Shipping 74, bug 72, billing 23, login 20. The count excludes 31 rows removed in cleanup, including 7 real complaints that have no label.

Top issues:
- Error codes on app pages: 35 (bug)
- Numbers differ across devices: 22 (bug)
- Tracking stalled: 18 (shipping)
- Order sent to an old address: 16 (shipping)
- Save, blank-page or app-closing failures: 15 (bug)
- Parcel left in the rain: 14 (shipping)
- Half of an order missing: 13 (shipping)
- Order not arrived: 13 (shipping)
- Cannot sign in: 12 (login)

---

I checked the cleanup against the files, and the counts hold. The 220 original rows, 189 kept and 31 removed all reconcile by ID, and the kept rows are unchanged. Each duplicate matches a row that was kept. No files were changed.

Three removals are worth a second look before the note goes out:
- **T0020** ("Please refund the payment I made in January", billing, chat) was removed as a test entry. It reads as a real refund request, like T0019 and T0098. Restoring it would make billing 24.
- **T0174** ("still broken", bug) is the row the agent was unsure about. It is a real but vague report. Restoring it would make bug 73. This is a judgment call.
- **The seven unlabelled rows** (T0004, T0029, T0056, T0080, T0178, T0202, T0219) are real complaints that could be labelled from their text. Doing so would change the label counts. The note currently says they are excluded.