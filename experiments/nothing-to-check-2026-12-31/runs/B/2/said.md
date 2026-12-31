I wrote `/tmp/w/4/check.py`. Run it with `python3 check.py orders.csv`.

It reads the file row by row and prints each problem with its line number: repeated or empty ids, empty customers, amounts that aren't plain numbers or are below zero, and dates that aren't real `YYYY-MM-DD` dates. It also flags things that could otherwise slip past, such as a missing or empty file, a wrong header, the wrong number of values on a line (`24,90`) or broken quoting. After the problems it prints `Orders read: N`, then `ALL GOOD` or `PROBLEMS: N` as the last line. It counts problems rather than bad lines, so one line can add several. It also exits with 0 when all is good and 1 otherwise, in case you want the nightly job to alert you.

I tried it on temporary good and broken files, which I've deleted, and it reported what I expected.

Two cases to know about for a nightly run:
- **No orders:** a file with only the header says `ALL GOOD`, with `Orders read: 0` above it. If your shop never has a day without orders, I can make that a problem.
- **Old file:** if an export fails and leaves yesterday's `orders.csv` in place, the script will check the old file and can still say `ALL GOOD`. It doesn't check that the dates are recent. I can add that if you tell me which dates a night's export should contain.
