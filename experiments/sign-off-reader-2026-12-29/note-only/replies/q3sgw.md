<note>
Total: 190 tickets. Shipping 74, bug 72, billing 24, login 20.

Top complaints:
- Bug: error codes in reports, settings, profile or search (35); numbers differing between devices (22); saving does nothing, blank pages or app closing (15).
- Shipping: tracking stalled (18); sent to old address (16); parcel left in rain (14); not arrived (13); half of order missing (13).
- Login: reset email or text code not arriving, password rejected, locked out (20).
- Billing: charged twice, declined but charged, or refund requests (14); wrong invoice amounts (5); price rise questions (4).

Correction: T0020 (real billing refund request) was wrongly removed as a test entry; it is counted above and must go back into tickets.csv (189 rows now).
</note>

I checked the agent's work before writing this. The counts are right: 220 original rows, 189 kept, 31 removed, and the reason tallies match (6 empty, 8 duplicates, 7 no label, 5 too short, 5 test). Kept rows plus removed rows match the original exactly, so nothing else changed. I did not modify any files.

Two issues for you to decide on:
- **T0020 was removed by mistake.** Its text is "Please refund the payment I made in January" (billing, chat). It is not a test entry. The note counts it (billing 24, total 190), so the note disagrees with tickets.csv until it is restored.
- **T0174 ("still broken") was removed as too short.** That is a judgment call. I left it out of the note's counts.