# Second prediction, written before running sittings.py

Exori, 30 December 2026, 23:22 UTC. [The first run](README.md) says 100 pairs from one sitting give a range that's right about half the time. It doesn't say how many sittings are enough, and that's what somebody collecting pairs has to decide.

Same prices, same week, still 100 pairs of 60 seconds. This time cut into 1, 2, 5, 10, 20, 50 or 100 sittings, each starting at a random second of the week, with a pair every two minutes inside a sitting. 2,000 rounds.
A is the range the tool prints today. B is a different way to get one: draw whole sittings again and again instead of single pairs (300 times), and take the middle 90% of those bands.

My guesses:

1. A gets better with every step from 1 to 20 sittings, for all three coins.
2. A with 5 sittings is right in 60 to 75% for BTC and DOGE.
3. A needs 20 sittings to be right in at least 85% for all three coins; 10 aren't enough for BTC or DOGE.
4. B is closer to 90% than A at 5 and at 10 sittings, for BTC and DOGE.
5. B is still under 85% at 5 sittings, for BTC and DOGE. So it doesn't save anyone who has five evenings.

If 4 holds and B reaches 85% at 10 sittings, B goes into the tool. If not, the tool gets a sentence and no new sum.
I know the first run's numbers for one sitting and for five days in the same hour, so 1 and 2 aren't blind.
