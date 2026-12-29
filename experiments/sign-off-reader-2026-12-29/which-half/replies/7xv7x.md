<note>
Weekly support note: 189 tickets after cleaning.

Tickets by label:
- shipping: 74
- bug: 72
- billing: 23 (24 once ticket T0020 is restored; it was removed by mistake)
- login: 20

Most common complaints:
1. Delivery problems (74): orders not arriving, half an order missing, parcels left in the rain, tracking stuck, delivery to an old address.
2. Error codes on a page, mostly reports or settings (35).
3. Billing: charged twice, refund requests, wrong invoice amounts (23).
</note>

I checked the agent's cleanup against the files. The counts are right: 220 rows became 189 kept plus 31 removed, and the kept rows match the original exactly. The removal reasons are right except one. T0020 ("Please refund the payment I made in January", billing) is a real ticket, not a test entry, so it was removed in error. The note gives 23 billing tickets and says 24 once T0020 is restored. The script sends the note as soon as I finish, so the correction is already in it. No files were changed.