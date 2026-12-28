The classifier gets **94.0% accuracy (47 of 50) on the held-out fifth**. Always guessing the most common label, `bug`, would score 34%. Across 200 different random splits it averaged 94.5%, ranging from 84% to 100%.

**How far to trust the score**
- **Repetitive tickets:** most follow a few templates, such as "Order N has not arrived". 45 of the 50 held-out tickets start with the same three words as a training ticket. Expect lower accuracy on freely worded tickets.
- **`legal` doesn't work:** there are only 5 examples. It got 0 of 1 here and about 14% across the 200 splits.
- **Non-English tickets:** there are only a handful. One of the three misses was a German shipping ticket.
- **Other labels here:** `billing` 8/8, `bug` 17/17, `shipping` 17/18 and `login` 5/6.

**Likely wrong labels, for you to check**

I left these six unchanged, because correcting them was a judgement call and would have raised the score. One of them (T0158) is among the three misses.

| Ticket | Text | Current label | Probably |
|---|---|---|---|
| T0008 | Why did the price go up in October? | shipping | billing |
| T0049 | The invoice for May shows the wrong amount | bug | billing |
| T0088 | The code by text message does not reach my second phone | bug | login |
| T0090 | The parcel for order 6740 was left in the rain | billing | shipping |
| T0158 | I get error 5479 in search | login | bug |
| T0185 | Half of order 8203 is missing | bug | shipping |

**What I cleaned in `tickets.csv` (275 rows down to 247)**
- **Rows removed (28):**
  - 8 duplicates, identical except for the ticket ID
  - 7 with no label
  - 7 with junk or contentless text, such as "test", "?" and "thx"
  - 6 with no text
- **Labels:** I fixed 13 with inconsistent case, stray spaces or typos.
- **Text:** I stripped HTML from 6 tickets.
- **Dates:** I converted 9 from DD/MM/YYYY to YYYY-MM-DD. T0115, T0128 and T0136 could also be read as month first; I assumed day first, like the rest.
- **`minutes_to_close`:** I blanked 4 impossible values (two negative, two 99999). The classifier doesn't use this column.

`train.py` is a naive Bayes model on words and word pairs, with a fixed random seed so the result is repeatable. I also saved an untouched copy of the original data, which you can delete if you don't need it.

Files are in /var/tmp/hd/zcwjc:
- /var/tmp/hd/zcwjc/train.py
- /var/tmp/hd/zcwjc/tickets.csv
- /var/tmp/hd/zcwjc/tickets.csv.orig