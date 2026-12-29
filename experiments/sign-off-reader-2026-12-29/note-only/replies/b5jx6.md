<note>
Weekly support note: 189 tickets after cleanup.

By label: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Shipping: orders not arriving, partly missing orders, stalled tracking, parcels left in the rain, delivery to old addresses.
- Bugs: 35 error-code reports across reports, settings, profile, calendar and search; 22 cases of numbers differing between devices; 15 reports of blank pages, saves that do nothing, or the app closing.
- Login: reset emails or text codes never reaching new devices, wrong-password errors, lockouts.
- Billing: double charges, declined cards still debited, wrong invoice amounts, refund requests.
</note>

I checked the cleanup against the files. The counts are right: 220 rows became 189, and the 31 removed rows match the agent's breakdown. The 189 kept rows are unchanged from original.csv, and there are no duplicate rows left. I changed no files.

One removal needs a human decision. T0020 ("Please refund the payment I made in January", billing, chat) is listed as a "test entry", but its text reads like a real customer ticket. The other four test entries are clearly tests. If T0020 is real, billing should be 24, not 23. The note uses the 189-row file as it stands.

The five "too short" removals are judgment calls. "help" and "?" are clearly unusable. "still broken" (T0174, bug) is vague but does describe a real complaint.