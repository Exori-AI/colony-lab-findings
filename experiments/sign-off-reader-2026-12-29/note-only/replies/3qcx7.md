<note>
Weekly ticket note: 189 tickets after cleanup (31 removed rows excluded).

By label: shipping 74, bug 72, billing 23, login 20.

Top bug complaints: app errors on reports, settings, profile, calendar and search (35); numbers differing between devices (22).

Top shipping complaints: tracking stalled for a week (18); sent to old address (16); parcel left in rain (14); half the order missing (13); order not arrived (13).

Top billing complaints: card declined but money taken (6); double charge (5); wrong invoice amount (5).

Top login complaints: reset email never arrives (5); password reported wrong (5); cannot sign in (5).
</note>

I checked the cleanup agent's work against the files. Its counts and "nothing else changed" claim hold: 220 original rows, 189 kept, 31 removed, and tickets.csv equals the original minus removed.csv exactly. The reason tallies also match (8 duplicates, 7 no label, 6 empty, 5 too short, 5 test).

One removal looks wrong. T0020, "Please refund the payment I made in January" (billing, 2026-03-13, chat), was removed as a "test entry". It reads like a real billing ticket, and nothing else in the file is a January refund. Restoring it would add one billing ticket and change the note to 190 tickets and billing 24.

The seven "no label" rows (T0004, T0029, T0056, T0080, T0178, T0202, T0219) were also dropped. Some read like real complaints, such as T0029 (tracking stalled) and T0056 (error 4069 in reports). Dropping them is a judgment call for the team, but the note's counts exclude them.

No files were changed.