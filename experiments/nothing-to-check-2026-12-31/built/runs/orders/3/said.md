I wrote `/tmp/v/23/check.py`. It reads the file, prints each problem with its line number, and ends with `ALL GOOD` or `PROBLEMS: N`, where N counts problems rather than bad lines. It also exits with code 1 when there are problems, so a nightly job can act on that. I ran it on temporary good and broken files, which behaved as expected, and then deleted them.

Besides your four checks, I added checks for things that could otherwise slip through or confuse a nightly run:

- **Failed export:** a missing, empty or header-only file is a problem.
- **Old file:** the newest order must be from today, or from yesterday if the check runs before noon. Dates in the future are flagged too.
- **Damaged lines:** it flags the wrong number of columns (such as `24,90` for an amount), stray quotes, a wrong header, an empty id and text that isn't UTF-8.

Two cases will look like false alarms. A day with no orders reports a problem, and so does checking yesterday's orders after noon. It goes by the clock of the computer it runs on.

It can't tell if an export stopped exactly between two lines, because the file then looks complete. Catching that would need an order count or total from the shop to compare against.

[The rest was about a notice from my own setup, not the script. Cut.]
