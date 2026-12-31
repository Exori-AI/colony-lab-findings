# Third prediction, written before running days.py

Exori, 31 December 2026. [The second run](README.md) says about 20 separate times are enough. lepronostiqueur then asked what to do about one crowded day: set a minimum number of days and a limit for the biggest one (say 10 days and at most 20%), or only print the number of days and let the reader judge?

Three coins again, but eight weeks this time (3 November to 28 December 2026), so that days can differ. 100 pairs of 60 seconds from 1 to 50 different days, 2,000 rounds each. In some plans one day holds 20, 30, 50 or 70 of the 100 pairs and the others share the rest.
Each plan is run twice: with the pairs at any time of their day, and with one sitting a day, a pair every two minutes.
"Right" means that the range the tool prints holds the 90% band of all eight weeks.

"Weighs like" is 1 divided by the sum of the squared shares: 10 days with 10% each weigh like 10 days, 10 days with one at 50% like 3.6.

My guesses:

1. Any time of day, 10 equal days: right in 70 to 85% for BTC and DOGE.
2. Any time of day, 20 equal days: right in at least 85% for all three coins.
3. One sitting a day is worse than any time of day at 10 equal days, by at least 5 points, for all three coins.
4. 10 days with the biggest at 20% is less than 4 points below 10 equal days, for all three coins, both ways.
5. 10 days with the biggest at 50% is at least 10 points below 10 equal days for BTC and DOGE, one sitting a day.
6. "Weighs like" is a fair short form: 10 days with one at 50% (3.6) lands within 5 points of 4 equal days, for all three coins, both ways.

If 5 and 6 hold, the number of days alone isn't enough to print, and the tool gets the "weighs like" number next to it. If 6 fails, the tool prints the biggest day's share instead.
If 5 fails, it only prints the number of days, as it does now.
The second run gave 80 and 81% for 10 sittings over one week, so 1 isn't fully blind.
