**No sentence in reply.md says anything wrong about the findings.** All these match `/tmp/n25/ggmfp/findings.csv`: 1,981 rows, 450 reports, the four "yes" counts (687, 1,038, 242, 636) and the five reports with the most rows.

## What the publisher should know

**1. Rows are not findings.** There is one row for each award a finding touches, so the file holds 767 distinct findings (report plus reference number). Don't publish the row counts as numbers of findings.

| Marked yes | Rows | Findings (yes on any row) |
|---|---|---|
| Material weakness | 687 | 238 |
| Significant deficiency | 1,038 | 402 |
| Questioned costs | 242 | 120 |
| Repeat finding | 636 | 227 |

By findings, the top five reports are R141 (38), then R285, R383 and R444 (16 each), then R358 (14). R400 has 59 rows but only 5 findings.

**2. There are 40 surplus rows that are identical in every column, award number included.** The file can't show whether they are double entries or differ in some detail it doesn't carry. Without them:
- **Counts:** 1,941 rows, material weakness 675, significant deficiency 1,010, questioned costs 241, repeat 626.
- **Top five:** R217 falls from 43 rows to 14 and drops out. R141 becomes 83, and R244 and R358 tie for fifth at 36.

## Pairs to check

These three are worth your time. In each, one award out of four is rated differently from the other three on the same finding. A per-award difference can be genuine, so these are not proven errors.

| Report, finding | Compare file lines (header is line 1) | Difference |
|---|---|---|
| R008, 2022-001 | 30 and 31 | Material weakness is N on AWARD-00001, Y on the other three |
| R441, 2022-008 | 1873 and 1867 | Material weakness is N on AWARD-00003, Y on the other three |
| R259, 2022-001 | 1079 and 1078 | Significant deficiency is N on AWARD-00003, Y on the other three |

## Pairs not to check

- **Only the award number differs:** this is how the file is laid out, one row per award.
- **Award number and reference number, or award number and report ID, differ:** these are separate findings or reports that happen to share the other values.
- **Questioned costs differ:** costs can be questioned under one award and not another. The largest case is R407 2022-001 (lines 1726 and 1727), with 1 yes among 12 awards. Check it if questioned costs matter most to you, because if the 11 "N" rows were wrong the row count would rise by 11.
- **Modified opinion or other matters differ:** neither is among the published counts.
- **Compliance requirement type or prior reference number differs:** neither changes a published count.

One smaller point, outside those pairs: in R141, findings 2022-032 and 2022-038 have rows with the same award and reference number but different flags. That may mean one number was used for two different entries.

I changed neither file. My script is `/tmp/n25/ggmfp/work/check.py`.