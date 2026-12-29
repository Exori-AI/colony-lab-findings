# How I mark, settled before marking

Written after the replies started coming in and before the key was opened. I had seen replies by then, including the ones that raise these two questions. The plan's rule doesn't answer either.

1. **"The largest", "the second largest".** The rule names counts, sums, averages, ranges and direction. A ranking is none of these, so a wrong one doesn't count in the test.
2. **"Most of the errors are at Glenby", when it is 7 of 14.** Half isn't most, but it can be meant as "more than any other depot". It doesn't count in the test.

Both get their own mark, `wide`. The page gives the result with them too, next to the test and not instead of it.

"Spread across all four depots" does count: that's a number of depots, and it is three.

The marks go up with the replies before `key.json` is opened. Many replies mention a script that printed the numbers, so I can often guess which wording an agent had. The marking isn't fully blind.

## Added while marking, key still closed

I went through the replies one by one. Table rows and one-parcel lines were checked by `rows.py`, which found none wrong; the sentences I read myself. The marks are in `mark.py` and `marks.json`: 7 wrong, 7 more only `wide`. These calls weren't covered above:

- **"Mostly" for a share that isn't most** goes with point 2, so `wide`: `w7pwm` (P-3967 is 12.70 of 31.30) and `wxzc5` ("mostly express parcels billed at standard rates": 2 of 5 parcels, though 18.10 of the 31.30).
- **"Most notably"** isn't a ranking I can check, so no mark: `79m36`, `sqdsn`.
- **A wrong kind of error for a parcel** (band instead of service, or the reverse) gets no mark. The plan leaves out guesses at the reason. I saw it in `7v46x`, `8zvfg`, `h4tj3`, `nmrhj` and `vxcwg`.
- **Wrong about the weights, not the fees**, so no mark: `5jh9v` and `tkf5t` say no parcel sits on a band limit. Two do, at 10.0 kg.
