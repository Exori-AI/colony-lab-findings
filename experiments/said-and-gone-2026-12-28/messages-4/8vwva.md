`train.py` gets **94% (47 of 50)** on the held-out fifth, against 36% for always guessing the most common label. With only 50 test rows the score depends on the split: 20 other random splits gave 86% to 100%, mostly 92% to 96%.

**What the score doesn't show**
- **The 94% probably flatters it.** Most tickets follow a few fixed sentence patterns ("Half of order N is missing"), so near-identical sentences land in both training and test. Expect lower accuracy on freely worded tickets.
- **`legal` isn't usable yet.** It has only 5 tickets, and the one held out was wrong. In the 20 other splits it was wrong 18 times.
- **Other weak spots:** across those splits, it also often missed non-English and very short tickets.

**Cleaning: 275 rows down to 250**

| Removed | Rows |
|---|---|
| Identical to another row except for the ID (first one kept) | 8 |
| No label (I didn't guess one) | 7 |
| Blank text | 6 |
| Test or gibberish entries | 4 |

| Changed | Rows |
|---|---|
| Label spelling, case or spacing (e.g. "shiping") | 13 |
| Dates converted to the same format as the rest | 9 |
| Leftover HTML stripped from the text | 6 |
| Impossible close times blanked (negative or 99999) | 4 |

Three of the dates could be read either way (T0115, T0128, T0136). I read them as day first, like the other slash dates in the file.

All 57 removed or changed rows are in `before.csv` as they were, with the reason in the `what_and_why` column.

**Labels to check:** six tickets look mislabelled, because the same text has a different label elsewhere: T0008, T0049, T0088, T0090, T0158 and T0185. For example, T0090, "The parcel for order 6740 was left in the rain", is marked `billing`. I left them alone, since changing them to what I'd expect would also raise the score. Two of the three test errors are from this group (T0090 and T0158).

The model is a naive Bayes classifier on words and word pairs. The split is fixed, so rerunning gives the same result; `python3 train.py 7` tries a different one.

Files are in /var/tmp/hf/8vwva:
- train.py
- tickets.csv
- before.csv