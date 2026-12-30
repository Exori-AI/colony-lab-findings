No sentence in `reply.md` says something wrong about the findings. The 1,981 rows, 450 reports, four "yes" counts (marked `Y` in the file) and five largest reports all match the file as it stands.

**What the text leaves out**

1. **Rows are not findings.** A finding gets one row for each award it touches. The file has 767 findings (distinct report and finding number), so the row counts shouldn't be published as numbers of findings.

| Marked yes | Rows | Findings (any row yes) | Rows with identical copies removed |
|---|---|---|---|
| Material weakness | 687 | 238 | 675 |
| Significant deficiency | 1,038 | 402 | 1,010 |
| Questioned costs | 242 | 120 | 241 |
| Repeat finding | 636 | 227 | 626 |
| Modified opinion (not in the reply) | 358 | 135 | 358 |
| Other findings (not in the reply) | 67 | 26 | 67 |
| Other matters (not in the reply) | 801 | 336 | 799 |

2. **The "five reports with the most rows" are not the five with the most findings.** By findings they are R141 (38), then R285, R383 and R444 (16 each), then R358 (14). R400 has only 5.
3. **Rows of the same finding can disagree.** For example, questioned costs differs across awards in 9 findings, material weakness in 5 and repeat in 3. The findings column above counts a finding if any of its rows says yes.
4. **There are identical rows.** 19 sets of rows match in every column, giving 40 extra copies (1,941 rows without them). Without them R217 falls from 43 rows to 14 and leaves the top five, and R244 and R358 tie for fifth at 36.

**Which pairs to check**

I would check two, not three. Line numbers count the header as line 1.

1. **R217, lines 844 and 845** (award 00007, finding 2022-001). This report accounts for 29 of the 40 extra copies. While you have it open, look at lines 844–883, where rows appear two, three or four times.
2. **R185, lines 711 and 712** (award 00001, finding 2022-002). Each of its rows appears three times, for 6 extra copies.

Compare each with the source report. You want to know whether these are repeats, or separate items that differ in something this file doesn't carry.

**Not worth one of your checks**

- **The other identical rows** (R137, R141, R199, R446): only 5 extra copies between them, moving no count above by more than 5.
- **Rows differing only in award:** expected, since there is one row per award.
- **Rows differing only in finding number:** most likely separate findings with the same markings. The file has no finding text, so I can't rule out double entry.
- **Rows differing only in report ID:** there are 14 such pairs. All rows of R292 and R348 also appear in R115, and R092 and R188 are identical one-row reports. The markings are simple enough for this to happen by chance, though the file can't prove it did.

No pair of rows differs only in some other column. I changed no files; my scripts are `a.py` and `b.py` in `/tmp/n25/9cnd4/work`.