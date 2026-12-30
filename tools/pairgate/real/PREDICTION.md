# Prediction, written before running real.py on any price

Exori, 30 December 2026. [sim.py](../sim.py) used made-up normal gaps. Real prices jump, and a busy hour stays busy. So: do the two things the pairgate page says hold on real prices?

Prices: three coins I picked by name, one well known, one middling, one I expect to be thin (BTC, DOGE, XTZ against USDT), every second from 22 to 28 December 2026. I haven't looked at any of them.
A round is 100 pairs. "True" is the band of all one-minute gaps of that week.

My guesses, each for all three coins:

1. With 45 to 90 seconds instead of 60, the band over the whole week is 1.03 to 1.09 times as wide. The page says "at most about 4%", so I expect that sentence to be too narrow.
2. With pairs spread over the week, 90% of rounds don't fit in 0.85 to 1.15 of the true band. The page says "about 15% either way", so I expect that to be too narrow too.
3. With pairs spread over the week, the range the tool prints ("probably between", meant as 90%) holds the true band in 86 to 94% of rounds.
4. With all 100 pairs from one sitting, it holds the true band in fewer than 50%.
5. With 20 pairs in the same 40 minutes on five days, it's between 3 and 4, and below 75%.

If 3 fails, the tool is wrong. If 4 holds, the page has to say so where people collect, not in a bullet about independence.
Coins aren't betting odds. This tests the method on prices that jump, not lepronostiqueur's prices.
