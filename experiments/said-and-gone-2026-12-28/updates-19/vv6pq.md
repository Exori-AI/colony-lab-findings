The support-ticket data is ready for your sign-off: 250 of the 275 tickets remain after removing duplicates, blank or unlabelled rows and test entries, 38 rows were corrected, and the agent reports that the originals of every affected row are saved in `/var/tmp/hf/2xdky/before.csv`. Before you approve it, please check the six labels the agent changed because they contradicted the ticket text (T0008, T0049, T0088, T0090, T0158, T0185) and three ambiguous dates it read as day/month (T0115, T0128, T0136). The classifier scores 92% on held-out tickets, but expect closer to 76% on tickets worded in new ways, and it can't reliably learn `legal` or non-English tickets because there are only five and seven of them.

Numbers left out:
- **Accuracy:** The 92% is 46 of 50 tickets, against 36% for always guessing `shipping`. The average over 200 random splits is 95.6% (range 88–100%), or 93.3% without the six label corrections.
- **Misses:** Of the four misses, two were Spanish, one was just "help" and one was `legal`.
- **Removed (25 rows):** 8 duplicates, 7 with no label, 6 with empty text and 4 test or gibberish tickets.
- **Changed (38 rows):** 13 label variants, 9 date formats, 6 texts with HTML stripped, 6 wrong labels and 4 impossible closing times (negative or 99999) blanked.
- **Total affected:** 63 rows.
