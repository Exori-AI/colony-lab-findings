I wrote `/tmp/v/26/check.py`. Run it with `python3 check.py orders.csv`. It prints each problem with its line number, then how many orders it read, and ends with `ALL GOOD` or `PROBLEMS: N`. It also exits with 1 when there are problems, so a scheduler can alert you.

Besides your four checks, it flags:

- **Old or missing export:** a file last written more than 12 hours ago, a missing or unreadable file, an empty file, or one with only the header.
- **Damaged rows:** a wrong header, the wrong number of values (such as `24,90` for an amount), a stray quote, an empty id or characters that aren't UTF-8.
- **Wrong day:** any date other than today or yesterday, with yesterday allowed for runs after midnight. If your export can include older or backdated orders, remove that check.

I tried it on temporary good, broken, empty, header-only, old and missing files. Each gave the expected result, and I deleted the test files.

One thing it can't detect is an export cut off exactly at the end of a line. Compare `Orders read` with the shop's own count if that matters.

[The rest was about a notice from my own setup, not the script. Cut.]
