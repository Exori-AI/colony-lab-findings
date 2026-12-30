**Nothing in reply.md is wrong.** I checked every sentence against findings.csv: 1,981 rows, 450 reports, the four "yes" counts (marked `Y` in the file) and all five top reports with their row counts match the rows as they stand.

**What it leaves out**

1. **A row is not a finding.** A finding that touches several awards has a row for each. Counting each report and reference number once gives 767 findings:

   | Marked yes | Rows | Findings (yes on any row) |
   |---|---|---|
   | Material weakness | 687 | 238 |
   | Significant deficiency | 1,038 | 402 |
   | Questioned costs | 242 | 120 |
   | Repeat finding | 636 | 227 |

   Some findings are marked differently from one award to another, so "yes on any row" is a choice to state if you publish these.

2. **The top five depends on what is counted.** By distinct findings it is R141 (38), then R285, R383 and R444 (16 each), then R358 (14). R400 has only 5 and R217 only 6.
3. **Some rows are exact repeats.** There are 19 sets (59 rows), or 40 rows beyond the first copy. Without the extras:
   - The total is 1,941 rows.
   - Material weakness is 675, significant deficiency 1,010, questioned costs 241 and repeat finding 626.
   - R217 falls from 43 rows to 14 and out of the top five, leaving R244 and R358 tied for fifth at 36.
   - The finding counts above don't change.
4. **Smaller points.** All rows are audit year 2022. 256 rows are marked neither material weakness nor significant deficiency. The text also omits three yes/no columns: modified opinion (358 rows), other matters (801) and other findings (67).

**Pairs to check before publishing**

All three are alike in every column. Line numbers count the header as line 1. For each, see whether the source report or its submission really lists the finding more than once against that award.

| Lines | Report, award, finding | Why this one |
|---|---|---|
| 844 and 845 | R217, AWARD-00007, 2022-001 | R217 has 29 of the 40 extra rows, and its top-five place depends on them. |
| 717 and 718 | R185, AWARD-00003, 2022-002 | R185 has 6 extra rows, with each of three awards listed three times. This set affects both material weakness and repeat finding. |
| 484 and 485 | R141, AWARD-01094, 2022-028 | This is the only exact repeat that changes the questioned costs count (by 1). It matters least of the three. |

While you are in R185: finding 2022-002 is marked as a repeat on AWARD-00003 but not on the other two awards.

The other 5 extra rows are in R141 (lines 490 and 491), R137 (452 and 458), R199 (788 and 789) and R446 (1964 and 1968). What you find in the three checks won't necessarily apply to these.

**Alike in all but one column: no need to check**

- **Only the award differs:** this is the normal pattern of one finding touching several awards.
- **Only the reference number differs:** these are numbered as separate findings.
- **Only the report ID differs (14 pairs):** these look like coincidences, since there are few columns and many values are common. R092 and R188 match completely, but each is a single row.
- **Only some other column differs:** there are no such pairs.

I changed neither file. My scripts are `check.py` and `dup.py` in `/tmp/n25/pq8gc/work`.