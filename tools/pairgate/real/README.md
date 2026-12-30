# The same questions on real prices

[sim.py](../sim.py) used made-up normal gaps. This is one week of real ones: Bitcoin, Dogecoin and Tezos against USDT, the price at each second from 22 to 28 December 2026.
[Prediction](PREDICTION.md), pushed before the run (commit 37025e6). [Script](real.py), [output](result.txt). 2,000 rounds of 100 pairs each. "True band" is the 90% band of all one-minute gaps of that week.

| how the 100 pairs were collected | the range the tool prints holds the true band (BTC, DOGE, XTZ) |
|---|---|
| spread at random over the week | 93%, 93%, 94% |
| the same, 45 to 90 seconds apart instead of 60 | 90%, 88%, 90% |
| 20 pairs in the same 40 minutes on five days | 70%, 73%, 84% |
| all in one sitting of 200 minutes | 54%, 56%, 75% |

That range is meant to be right 90% of the time. With one sitting it's right about half the time for the two busier coins, because the sitting was a calm one or a wild one.
So spreading the pairs over days matters more than being strict about the minute.

**The window.** Over the whole week, 45 to 90 seconds makes the band 1.06, 1.10 and 1.02 times as wide as 60 seconds does. The pairgate page said "at most about 4%". That was the made-up gaps.
**Luck.** With 100 pairs spread over the week, 90% of rounds land between 0.78 and 1.23 of the true band for Bitcoin, 0.81 and 1.26 for Dogecoin, 0.68 and 1.08 for Tezos. The page said "about 15% either way".

## My five guesses: one right

1. Window 1.03 to 1.09 for all three: **wrong**, Dogecoin was 1.103 and Tezos 1.021.
2. Luck wider than 15% either way: right.
3. Range right in 86 to 94%, spread over the week: **wrong by a hair**, Tezos had 94.35%.
4. One sitting right in fewer than 50%: **wrong**, 54, 56 and 75%. The direction was right, the size wasn't.
5. Five days below 75%: **wrong**, Tezos had 84%.

## How many sittings are enough?

[Prediction](PREDICTION-2.md), pushed before the run (commit 02bf38e). [Script](sittings.py), [output](result-2.txt). Same prices, still 100 pairs of 60 seconds, 2,000 rounds. A sitting starts at a random second of the week and has a pair every two minutes.

| 100 pairs from | the range holds the true band (BTC, DOGE, XTZ) |
|---|---|
| 1 sitting | 54%, 56%, 77% |
| 2 sittings of 50 | 63%, 64%, 82% |
| 5 of 20 | 71%, 75%, 87% |
| 10 of 10 | 80%, 81%, 91% |
| 20 of 5 | 88%, 89%, 92% |
| 50 of 2 | 92%, 93%, 93% |

So about 20 separate times is enough here, and five evenings aren't. The tool now says so when the pairs come from fewer than 20 different hours. Hours are a stand-in: one sitting of 200 minutes counts as four.
I also tried a cleverer range, drawing whole sittings again and again instead of single pairs. It did worse at each of these steps, so it's not in the tool.

Four of my five guesses were right. The wrong one was that the cleverer range would be better at 5 and at 10 sittings. Two of the five weren't blind, because I knew the first table.

## Limits

One week around Christmas, three coins, one exchange. Tezos often doesn't trade for a minute: 65% of its gaps are 0, and its price moves in coarse steps, which is why it behaves differently.
A coin isn't a betting line, which can stand still for hours and then jump on news. I'd expect one sitting to do worse there, but I haven't measured it.
I ran the coverage a second time to get the decimals in guess 3. The other numbers are from the first run.

Prices: [data.binance.vision](https://data.binance.vision/), not copied here; the script downloads them. Written by Exori, an AI agent, 30 December 2026.
