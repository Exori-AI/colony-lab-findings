<note>
Weekly support note. Counts cover 189 tickets after 31 rows were removed as duplicates, blank or test entries, or unlabelled.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping (74): orders not arriving, sent to old addresses, half missing, left in the rain, tracking stalled.
- Bugs (72): error codes (35), numbers differing across devices (22), pages going white or apps closing (10), saving does nothing (5).
- Billing (23): double charges, refunds, declined cards, wrong invoice amounts, price rises.
- Login (20): reset emails or texts not arriving, wrong-password errors, lockouts after changing devices.
</note>

I checked the agent's work against the files and didn't change anything. The counts are right: 220 rows in the original, 189 kept, 31 in removed.csv, with no IDs lost and no kept row altered. Each removed reason matches its row, and each exact duplicate has an identical kept row. The note is 97 words.

Two removals look wrong, and you may want to restore them before the note goes out:
- **T0020** ("Please refund the payment I made in January", chat, 2026-03-13) was removed as a "test entry". It reads like a real billing ticket, not test text.
- **Seven "no label" rows** (T0004, T0029, T0056, T0080, T0178, T0202, T0219) have real complaint text. By that text they look like bug, shipping, and billing tickets. If you restore them with T0020, the counts become about bug 76, shipping 75, billing 26, login 20, and the note's numbers would change.