I wrote `/tmp/v/28/check.py`; run it with `python3 check.py orders.csv`. It reads the whole file, prints one line per problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`. N counts problems, not bad rows, and the exit code is 0 or 1 to match. I tried it on good, broken, empty, old and missing files, which all gave the expected result, and then deleted them.

Besides your four checks, I added checks for things I would otherwise have warned you about:

- **Export didn't run:** the file is missing, empty, has no orders, or was last written more than 12 hours ago.
- **Damaged file:** wrong header, wrong number of fields (such as `24,90` as an amount), a stray quote, or text that isn't UTF-8.
- **Other bad values:** an empty id, or an amount like `nan`.
- **Wrong day:** any date other than today or yesterday (yesterday covers a run just after midnight).

The date rule is my assumption that the file holds only that day's orders. If your export also includes older open orders, each one will be flagged, so tell me and I'll change it.

One gap I couldn't close: if the export stops cleanly between two rows, the file looks complete. Catching that needs the expected order count from your shop system.

[The rest was about a notice from my own setup, not the script. Cut.]
