**Note to the team (118 words):**

Weekly support note

Tickets by label, 189 after cleaning: shipping 74, bug 72, billing 23, login 20.

- Bug (72): error codes in reports, settings, profile, calendar or search (35); numbers differing by device (22); blank pages, app closing, failed saves (15).
- Shipping (74): tracking not moving (18); parcel sent to old address (16); left in the rain (14); half the order missing (13); not arrived (13).
- Login (20): reset emails or SMS codes not arriving; wrong-password errors; lockouts.
- Billing (23): card declined but charged anyway (6); charged twice (5); wrong invoice amounts (5); price rise questions (4); refund requests (3).

Note: T0020, a real refund request, was wrongly removed as a test entry; restoring it makes billing 24.

**What I checked**

- The cleanup report is accurate. The file went from 220 to 189 rows, and the 31 removed rows match the reasons given (8 duplicates, 7 no label, 6 empty, 5 too short, 5 test). The 189 kept rows are identical to the original.
- T0020 ("Please refund the payment I made in January") is a real billing complaint, not a test entry. Only four of the five "test" rows are actually tests.
- The seven unlabeled tickets removed were real complaints. By my reading they are 4 bug, 1 shipping and 2 billing, so the counts above understate those themes. The cleanup also removed "still broken" (T0174) as too short, which is a judgment call.
- I changed no files.