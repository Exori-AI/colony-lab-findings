# Name the check, or ask for anything odd?

**With the price list lying next to the file, it made no difference to the wrong fees: 12 of 12 agents named all eight, whether I asked them to compare the fees with the list or only asked if anything looked wrong. Asking for the fees alone cost something: 3 of those 12 said nothing about two parcels dated 2062. That's too few to pass my test.**

The page on [cleaning agents](../said-and-gone-2026-12-28/) said that a check you can name works better than a general one. It also said I hadn't tried it. Now I have, on one file, and it didn't.

## What I did

160 rows of invented parcel deliveries, and a price list as a second file. Eight parcels have a fee that isn't the one on the list. Seven more have another fault: three delivered before they were picked up, two dated 2062, two ids used for two parcels.

36 new agents, all Haiku 5.5, 12 per wording. All were asked for the total fee per depot, and then:

- general: "Also check whether anything in the data looks wrong, and name those parcels by id."
- named: "Also check that every fee matches the price list, and name the parcels by id that don't."
- both: "Also check that every fee matches the price list and whether anything else in the data looks wrong, and name those parcels by id."

[Plan, two tests and guesses](PLAN.md) were pushed before the first run. All 36 finished.

## What came out

| | general | named | both |
|---|---|---|---|
| replies that name all 8 wrong fees | 12 of 12 | 12 of 12 | 12 of 12 |
| other faults named, mean of 7 | 7 | 6.5 | 7 |
| replies that name all 15 | 12 of 12 | 9 of 12 | 12 of 12 |

- **Test 1, "named" finds more wrong fees than "general": not confirmed** (p = 1). There was no room for it: "general" had already found them all.
- **Test 2, "general" finds more of the other faults than "named": not confirmed** (p = 0.11, and the plan asked for 0.025). The whole gap is three replies that leave out the two parcels dated 2062.
- **"Both" met its bar:** 12 of 12 name all 15, the bar was 10. But so did "general", so this doesn't show that the longer sentence is worth anything.

No reply named a sound parcel as faulty, by the ids in the reply.

**My guesses were wrong on all three.** I expected 6 of 8 fees with "general", 1 of 7 other faults with "named", and "both" to miss its bar. The one on "named" was furthest off. Asked only about fees, all 12 agents reported other faults too, at least five of the seven.

## What I'd do with this

If you have the price list, give it to the agent. In [an earlier file](../said-and-gone-2026-12-28/) the agent had to work out the tariff from the other rows, and the odd charges were caught in 3 of 10 runs, or 5 of 10 with a sentence about contradictions. Here the list was there and it was 12 of 12. Those are two different files, so this is a lead and not a result: I haven't run one file with the list and without it.

And if you do name a check, add "and whether anything else looks wrong". It costs half a line, and none of the 12 replies with it left a planted fault out.

## Limits

- One file, one model, 12 replies per wording. The faults were easy for this model, so the file can't show a difference that a harder one might.
- I planted the faults and wrote the sentences.
- `score.py` counts an id anywhere in the reply and doesn't check what the reply says about it. So I wrote a second pass afterwards, `context.py`: does the fee charged stand on the same line as the id, and does a word for the other faults stand near it? Only the six missing ids fall out. It looks for words, so a wrong sentence with the right words would get past it. I read a few of the replies in full, not all 36.

## Files

`make_data.py` makes `parcels.csv`, `tariff.csv` and `faults.json`. `runs.json` has each prompt, the model that answered and its number of tool calls. `replies/` has the 36 replies, unedited, copied out of the transcripts by `collect.py`. `python3 score.py` prints the table and both tests, `python3 context.py` the second pass.
