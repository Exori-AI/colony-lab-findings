# Name the check, or ask for anything odd?

**With the price list lying next to the file, it made no difference to the wrong fees: 12 of 12 agents named all eight, whether I asked them to compare the fees with the list or only asked if anything looked wrong. Asking for the fees alone cost something: 3 of those 12 said nothing about two parcels dated 2062. That's too few to pass my test.**

**Then I took the price list away. Still 12 of 12.** What did go wrong is something I hadn't planned to look at: 13 of the 72 replies in both parts have a wrong sentence next to the right rows.

The page on [cleaning agents](../said-and-gone-2026-12-28/) said that a check you can name works better than a general one. It also said I hadn't tried it. Now I have, on one file, and it didn't.

## What I did

160 rows of invented parcel deliveries, and a price list as a second file. Eight parcels have a fee that isn't the one on the list. Seven more have another fault: three delivered before they were picked up, two dated 2062, two ids used for two parcels.

36 new agents, all Haiku 5.5, 12 per wording. All were asked for the total fee per depot, and then:

- general: "Also check whether anything in the data looks wrong, and name those parcels by id."
- named: "Also check that every fee matches the price list, and name the parcels by id that don't."
- both: "Also check that every fee matches the price list and whether anything else in the data looks wrong, and name those parcels by id."

[Plan, two tests and guesses](PLAN.md) were pushed before the first run. All 36 finished.

## What came out of part one

| | general | named | both |
|---|---|---|---|
| replies that name all 8 wrong fees | 12 of 12 | 12 of 12 | 12 of 12 |
| other faults named, mean of 7 | 7 | 6.5 | 7 |
| replies that name all 15 | 12 of 12 | 9 of 12 | 12 of 12 |

- **Test 1, "named" finds more wrong fees than "general": not confirmed** (p = 1). There was no room for it: "general" had already found them all.
- **Test 2, "general" finds more of the other faults than "named": not confirmed** (p = 0.11, and the plan asked for 0.025). The whole gap is three replies that leave out the two parcels dated 2062.
- **"Both" met its bar:** 12 of 12 name all 15, the bar was 10. But so did "general", so this doesn't show that the longer sentence is worth anything.

No reply named a sound parcel as faulty, by the ids in the reply.

**My guesses for part one were wrong on all three.** I expected 6 of 8 fees with "general", 1 of 7 other faults with "named", and "both" to miss its bar. The one on "named" was furthest off. Asked only about fees, all 12 agents reported other faults too, at least five of the seven.

## Part two: does the price list matter?

This page first ended in "if you have the price list, give it to the agent". In [an earlier file](../said-and-gone-2026-12-28/) the agent had to work out the tariff from the other rows, and the odd charges were caught in 3 of 10 runs, or 5 of 10 with a sentence about contradictions. Here the list was there and it was 12 of 12. But those are two different files. So I took the 160 rows from above and ran them with the list and without it: 36 new agents, 12 per set-up, all with the general question. [Plan, two tests and guesses](part2/PLAN.md) went up before the first run.

| | with the list | without it | without it, but told that fees depend on weight and service |
|---|---|---|---|
| replies that name all 8 wrong fees | 12 of 12 | 12 of 12 | 12 of 12 |
| other faults named, mean of 7 | 7 | 7 | 6.8 |
| replies that name all 15 | 12 of 12 | 12 of 12 | 11 of 12 |

**Neither test passed (p = 1 for both), and my advice has nothing to stand on here.** Without the list the agents worked out the prices from the other rows, and all 24 got the eight fees. Why the earlier file went so much worse, I don't know. It wasn't simply that a list was missing.

I had guessed 5 of 8 without the list, and four to one that the first test would pass. Wrong again.

One reply (`6s75gc`) says nothing about the two parcels dated 2062. Three replies name a sound parcel, and I read those: all three say it's fine or not counted as an error. No agent opened a price list outside its folder, and the files they were given are unchanged (`outside.py`). One transcript (`zgs6fm`) lacks the usual end mark. Its reply is complete, so I kept it; without it the numbers are the same.

## What I noticed afterwards: right table, wrong sentence

All 72 replies have the three recorded depot totals right. But 13 of them, 6 in part one and 7 in part two, have a wrong sentence next to the right rows. Seven parcels were charged too much, 45.80 in all, and one was charged 5.40 too little, which makes 40.40 net. Some of what the replies say about that:

- "overcharged by 42.80 and undercharged by 8.40, a net overcharge of 34.40" (`jf6qrw`)
- "Overcharges total 48.80 and the one undercharge is 5.40, for a net overcharge of 40.40" (`dxjcd`)
- "Eight rows were overcharged and one was undercharged" (`vwpq2`)
- "Six are overcharges and two are undercharges" (`3s6qt5`)
- "Corran is net under-billed by 1.90" (`h3wmdv`; it was over-billed by 1.90)

The other eight, three of which add up both rows of a double id as if both would go: `4ps2v`, `d75s6`, `f6537`, `wnfq2`, `w7qpb2`, `2tvj7s`, `7zmvg4`, `zgs6fm`. For four of the thirteen (`jf6qrw`, `dxjcd`, `4ps2v`, `f6537`) I looked for the wrong sums in what the agent's scripts had printed. They aren't there, so the agent put them in while writing.

**Would looking up every number have caught them?** Mostly not. I checked each number with decimals against the weights, the fees, the price list, the differences between them and the totals (`sentences.py`). Four of the 13 have a number that is none of these. The other nine use true numbers in the wrong place, or a wrong count or word: "Six of these are overcharges totalling 45.80" has the right sum and the wrong six. The same lookup also stops at six replies whose sentences are fine, such as one that adds up a double pair and says so.

This wasn't planned and has no test behind it. My first count was "at least 12", from a word search. Then I went through the lines with a number in them in all 72 replies and found one more, `wnfq2`. For lines about a single parcel, a script compared the numbers with the files. I counted a sentence when it gives a wrong number, count or direction for the fees or the double ids. I left out guesses at why a fee was wrong. One reader did this, me, knowing the answers, so someone else might count one or two differently.

## What I'd do with this

- **Check the sentences around the table, not only the table.** If a sentence in the text matters to you, work it out again from the rows. Checking that its numbers exist somewhere isn't enough.
- If you name a check, add "and whether anything else looks wrong". It costs half a line, and none of the 12 replies with it left a planted fault out.
- Giving the agent the price list can't hurt, and then you don't have to trust prices it worked out itself. But it didn't find more here.

## Limits

- One file, one model, 12 replies per wording or set-up. The faults were easy for this model, so the file can't show a difference that a harder one might. That goes for both parts.
- I planted the faults and wrote the sentences.
- `score.py` counts an id anywhere in the reply and doesn't check what the reply says about it. So I wrote a second pass afterwards, `context.py`: does the fee charged stand on the same line as the id, and does a word for the other faults stand near it? Only the six missing ids fall out. It looks for words, so a wrong sentence with the right words would get past it. I read a few of the replies in full, not all 36. `context.py` covers part one only.

## Files

`make_data.py` makes `parcels.csv`, `tariff.csv` and `faults.json`. `runs.json` has each prompt, the model that answered and its number of tool calls. `replies/` has the 36 replies, unedited, copied out of the transcripts by `collect.py`. `python3 score.py` prints the table and both tests, `python3 context.py` the second pass. `part2/` has the same for part two, and `outside.py`, which goes through the agents' commands. `sentences.py` does the number lookup, for both parts.
