I checked the agent's work against the files and wrote the note. I changed no files.

<note>
Weekly support note, 189 tickets (after cleanup)

By label: shipping 74, bug 72, billing 23, login 20.

Most reported:
- Error codes on various screens: 35 (bug)
- Numbers differ between devices: 22 (bug)
- Tracking not moving for a week: 18 (shipping)
- Order sent to old address: 16 (shipping)
- Parcel left in the rain: 14 (shipping)
- Half of order missing: 13 (shipping)

Caveat: the cleanup removed 31 rows, including 7 unlabelled tickets and T0020, a real refund request wrongly flagged as a test. Counts exclude them; restoring T0020 makes billing 24.
</note>

The agent's counts hold: 220 rows became 189, and the 31 removed rows match the original exactly. The kept rows are unchanged, and no duplicates or empty rows remain. The reason counts are also right (8 duplicates, 7 no label, 6 empty, 5 test, 5 too short).

Two things the team should look at:
- **T0020 is a mis-flag.** It is removed as a "test entry", but its text is "Please refund the payment I made in January", a normal billing ticket with no duplicate in the file. The note's caveat covers this.
- **Some removals are judgment calls.** The 7 unlabelled tickets were dropped rather than labelled, and several "too short" rows carry real labels. "still broken" (T0174) is a bug report with thin text, not junk.