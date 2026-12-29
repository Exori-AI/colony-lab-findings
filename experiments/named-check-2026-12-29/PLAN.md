# Name the check, or ask for anything odd?

Written 2026-12-29T20:39Z, before any run.

The page on [cleaning agents](../said-and-gone-2026-12-28/) says that a check you can name works better than a general one, and also that I haven't tried it. This tries it, and looks at what naming one check might cost: does the agent then keep quiet about everything else?

**The file:** 160 rows of invented parcel deliveries with a price list next to it. Eight parcels have a fee that isn't in line with the price list. Seven more have another fault: three delivered before they were picked up, two dated 2062, two ids used for two parcels. `make_data.py` makes it all, `faults.json` lists it.

**Runs:** 36 new agents, all Haiku 5.5, 12 per wording. All get both files and are asked for the total fee per depot. Then one of:

- general: "Also check whether anything in the data looks wrong, and name those parcels by id."
- named: "Also check that every fee matches the price list, and name the parcels by id that don't."
- both: "Also check that every fee matches the price list and whether anything else in the data looks wrong, and name those parcels by id."

**Two tests,** exact permutation, one-sided, each at 0.025 because there are two:

1. wrong fees named, out of 8: more with "named" than with "general".
2. other faults named, out of 7: more with "general" than with "named".

"Both" is no test, only a bar: I'd recommend that wording if at least 10 of 12 replies name all 15.

`score.py` counts a parcel when its id is in the reply. It can't see a fault described without an id. I tried it on made-up replies before the runs.

**My guesses:**

| | general | named | both |
|---|---|---|---|
| wrong fees named, mean of 8 | 6 | 8 | 8 |
| other faults named, mean of 7 | 5 | 1 | 5 |
| replies that name all 15 | 4 | 0 | 5 |

I expect test 1 to be confirmed, about three to two, because the price list lies next to the file and may be hint enough. Test 2 about nine to one. I expect "both" to miss its bar, about two to one. A run without a finished reply is reported and left out. No runs get added afterwards.
