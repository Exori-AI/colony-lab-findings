<note>
Weekly ticket note: 189 tickets after cleanup.

Labels: shipping 74, bug 72, billing 23, login 20.

Top complaints:
- Error codes shown in the app (35 bug tickets)
- Numbers differing across devices (22)
- Tracking not moving for a week (18)
- Orders sent to an old address (16)
- Locked out or unable to sign in (7)

Correction: T0020, a real billing refund request, was removed by mistake as a test entry. Once it is restored, billing is 24 and the total is 190.
</note>

I checked the agent's cleanup against the files. The removed IDs match the original minus the kept file exactly, no kept row changed, and the label counts add up to 189.

One problem: T0020 ("Please refund the payment I made in January", billing, chat) is a real ticket, not a test entry. Its text appears nowhere else in the data, so the "test entry" reason is wrong. The note includes the correction. Two other removals are judgment calls: T0174 "still broken" was dropped as too short, and it is arguably usable. I changed no files.

Files:
- /var/tmp/ws/v4ktw/tickets.csv
- /var/tmp/ws/v4ktw/removed.csv
- /var/tmp/ws/v4ktw/original.csv