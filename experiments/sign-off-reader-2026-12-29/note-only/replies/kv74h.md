I checked the cleanup against the original file. The counts match, and the kept file is exactly the original minus the 31 removed rows with no other edits. I changed no files.

<note>
Support ticket summary: 189 tickets, dated January to December 2026.

31 rows were removed before counting: duplicates, blank or too-short text, missing labels, and test entries.

By label: Shipping 74, Bug 72, Billing 23, Login 20.

Most common complaints:
1. App error codes (35, bug)
2. Numbers differ between devices (22, bug)
3. Tracking has stalled (18, shipping)
4. Parcel sent to old address (16, shipping)
5. Parcel left in the rain (14, shipping)
</note>

Things to check before this goes out:

- **This is not a weekly file.** The tickets span all of 2026, so I titled the note as a summary of the whole file. For a true weekly figure, the file needs filtering by date first.
- **One removed row may be a real ticket.** T0020, "Please refund the payment I made in January", is labelled "test entry" but reads like a genuine refund request. If it is real, Billing becomes 24 and the refund theme 4. The note doesn't include it. Its removal is in `/var/tmp/wn/kv74h/removed.csv`.
- **Two short-text removals are judgment calls.** T0174 "still broken" and T0183 "?" were removed as too short. They are not mentioned in the note.