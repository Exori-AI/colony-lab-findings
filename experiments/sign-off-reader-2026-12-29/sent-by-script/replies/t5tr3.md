I checked the agent's cleanup and the counts hold. I changed no files.

<note>
Weekly ticket note: 189 tickets after cleanup (220 before; 31 removed: 6 empty, 8 duplicates, 7 without a label, 5 too short, 5 test entries; see removed.csv).

Tickets by label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: tracking not moving for a week (18), parcel left in the rain (14), half of an order missing (13).
- Bug: "I get error [code]" (35), numbers differ between devices (20).
- Billing: card declined but money still taken (6), charged twice (5), wrong invoice amount (5).
- Login: reset email never arrives (5), cannot sign in (5), password reported wrong (4).
</note>

Checks I ran:
- The kept file plus the 31 removed rows equals the original 220. Nothing else changed.
- The removal reasons add up to 31 and match the agent's breakdown.
- The eight duplicates each match a kept row.
- Label counts sum to 189.

One judgment call to review: "still broken" (T0174) was removed as too short, but it may be a real complaint.