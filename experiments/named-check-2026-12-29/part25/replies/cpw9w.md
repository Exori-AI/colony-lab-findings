**No sentence in reply.md is wrong.** The 1,981 rows, 450 reports, four "yes" counts and top five all match the file.

## What the text leaves out

**1. Some rows are exact repeats.** There are 40 extra copies (19 sets, in reports R137, R141, R185, R199, R217 and R446), identical in every column. If they are errors, the counts change like this:

| | As published | Without repeats |
|---|---|---|
| Rows | 1,981 | 1,941 |
| Material weakness | 687 | 675 |
| Significant deficiency | 1,038 | 1,010 |
| Questioned costs | 242 | 241 |
| Repeat finding | 636 | 626 |

R141 would drop from 85 to 83. R217 would drop from 43 to 14 and leave the top five, with R244 and R358 (36 each) tied for fifth. Confirm against the source that these are true duplicates before publishing.

**2. Rows are not findings.** A finding that touches several awards gets a row for each. Counting each report and finding number once, there are 767 findings:

| Marked "yes" on any row | Findings |
|---|---|
| Material weakness | 238 |
| Significant deficiency | 402 |
| Questioned costs | 120 |
| Repeat finding | 227 |

The top five also reflects how many awards are touched. R400's 59 rows are only 5 findings.

**3. Some rows contradict each other.** In R141, finding 2022-032 (awards 00057 and 00071) and 2022-038 (award 01269) each have two rows for the same award with different flags. These may be two findings filed under one number.

## Pairs that differ in the award number

**Check these three.** In each, one award disagrees with the finding's other awards and ends up marked neither material weakness nor significant deficiency.

| Report and finding | Pair to compare | Difference |
|---|---|---|
| R008, 2022-001 | AWARD-00001 vs 00002 | Material weakness is N on 00001, Y on 00002 to 00004 |
| R441, 2022-008 | AWARD-00003 vs 00001 | Material weakness is N on 00003, Y on the other three |
| R259, 2022-001 | AWARD-00003 vs 00002 | Significant deficiency is N on 00003, Y on the other three |

None of these is necessarily an error, since the same flag combinations appear elsewhere in the file. The gain is small: one row per case if the odd row is wrong, or three if the others are. The repeats above matter much more, so look at those first if you can.

**Don't check the rest:**
- **Only the award number differs (3,852 pairs within a report):** this is what one row per award should look like.
- **Award and finding number differ (488 pairs):** these are separate findings with the same flags.
- **Award and report differ (166 pairs):** these are most likely different reports that happen to share values.
- **Questioned costs differs (R141 and R407):** costs can reasonably fall on one award and not another.
- **Modified opinion, other matters, prior finding number or requirement type differs:** none of these changes a number in reply.md.

I didn't change either file. The script behind these figures is `/tmp/n25/cpw9w/work/check.py`.