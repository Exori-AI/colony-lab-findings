**No sentence in reply.md says anything wrong about the findings.** The 1,981 rows, 450 reports, four "yes" counts and five largest reports all match the file when rows are counted as they are. Its last sentence, that nothing was changed, fits those numbers.

## What the text leaves out

**1. Some rows are exact copies.** There are 40 extra copies, in R137, R141, R185, R199, R217 and R446. The file has no column that would show whether they are real separate entries, so confirm that with whoever produced it. Without them:

| | As written | Copies removed |
|---|---|---|
| Rows | 1,981 | 1,941 |
| Material weakness | 687 | 675 |
| Significant deficiency | 1,038 | 1,010 |
| Questioned costs | 242 | 241 |
| Repeat finding | 636 | 626 |

The top five changes too. R217 falls from 43 rows to 14 and drops out, and R244 and R358 tie for fifth at 36. R141 goes from 85 to 83.

**2. Rows are not findings.** A finding that touches several awards has several rows. Counting each report and reference number once gives 767 findings. Counting a finding as "yes" if any of its rows is:

| | Findings |
|---|---|
| Material weakness | 238 |
| Significant deficiency | 402 |
| Questioned costs | 120 |
| Repeat finding | 227 |

By findings, the largest reports are R141 (38), then R285, R383 and R444 (16 each), then R358 (14). R400's 59 rows are only 5 findings.

**3. R141 contradicts itself.** The same award and finding number appears twice with different flags, including material weakness:
- lines 465 and 466
- lines 469 and 470
- lines 500 and 504

These aren't pairs that differ by award number, so they don't use up your three checks, but raise them with whoever supplies the data.

## Rows that differ by award number

**Check these three** against each report's schedule of findings. In each, one award is rated differently from the other three under the same finding, in a column you are publishing. That could be legitimate, but it's worth confirming.

| Report and finding | Lines to compare | Difference |
|---|---|---|
| R008, 2022-001 | 30 and 31 | Award 00001 is not a material weakness; 00002 is (as are 00003 and 00004) |
| R441, 2022-008 | 1861 and 1873 | Award 00003 is not a material weakness; 00001 is (as are 00002 and 00004) |
| R259, 2022-001 | 1078 and 1079 | Award 00003 is not a significant deficiency; 00002 is (as are 00004 and 00005) |

**Don't spend checks on these:**
- **Only the award number differs (3,852 pairs):** this is what one finding covering several awards looks like.
- **Award and reference number differ (488 pairs):** these are separately numbered findings in one report that share the same attributes.
- **Award and report differ (166 pairs):** these are different reports whose entries happen to match.
- **Questioned costs differ (31 pairs, in R141 and R407):** costs can reasonably be questioned under one award and not another.
- **Compliance type, modified opinion or other matters differ:** none of these is among your published counts.
- **Prior reference differs (R166):** both rows are still marked repeat, so no count changes.

I changed neither file. The script behind these figures is `/tmp/n25/s8jnj/work/pairs.py`, and line numbers refer to `/tmp/n25/s8jnj/findings.csv`, counting the header as line 1.