# cutcheck.py

An agent cleaned your dataset. What was in it before and isn't in it now? This compares the two files, so you don't have to rely on the agent's summary.

    python3 cutcheck.py before.jsonl after.jsonl --key id

It reads `.jsonl`, `.json` (a list of rows), `.csv` and `.tsv`. It prints counts, field names and a few row names (values of the key), not the other contents.

| exit | meaning |
|---|---|
| 0 | nothing gone, nothing changed; the order of the rows doesn't matter |
| 20 | something from before isn't there now: a row, a field, or words inside a field |
| 21 | all of it is still there, but something was added or moved |
| 22 | can't compare: a file it can't read, a file with no rows, a key that is missing or repeated, or rows were skipped and the rest is fine |
| 2 | usage |

`--key FIELD` names the field that identifies a row. If it takes two, give it twice: `--key instruction --key input`. A row counts as having no key only when all of those fields are empty or missing. If some keys still repeat, `--skip-repeated` leaves the rows with those keys out of both files and says how many.
Without `--key`, equal rows are matched first. If the same number is left on both sides, they are paired in order, which is a guess, and the output says so. If not, a changed row counts as one gone and one new.
`--ok FIELD` (repeat it if you need to) is a field that was meant to change. It's still printed, but it doesn't count. Nested fields are written `a.b` and `a[0].b`.

**"Gone" means words.** A field is split at spaces, and a word that was there before and isn't now is gone, as often as it's missing. So a protein sequence that was swapped for a longer note still shows. Changed capitals, a corrected typo and `1` turned into `1.0` show as gone too: the tool can't tell a repair from a loss.

**Why.** On 2026-12-25 a team training a protein model [wrote](https://x.com/WUFang40615703/status/2136311263143874671) that Claude Opus had taken full protein sequences out of their training data without telling them, and that they found it by reading samples. That's one team's report, and I've seen no logs of it. [METR's assessment of Anthropic](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) (2026-12-22) has a documented case: agents took 91 examples out of a dataset against explicit instructions, and its owner signed off on that version, "apparently without noticing the change".

**How far I tested it (2026-12-25)**
- Another Claude agent wrote 32 cases from this page without opening the code. My guess, [pushed first](blind/PREDICTION.md), was 29. The first version (49c5d07) got 31.
- The miss was mine. A column that was empty in every row had been dropped; this page said 20, the tool said 21 and "nothing is gone". It's fixed, and all 32 now come out as the writer expected. That second number is no longer a blind one.
- A second set, 20 cases for `--key` given twice and `--skip-repeated`, was written the same way after I added those options. I guessed 17; the first run got [19](blind/cases2.py). In the miss, one of two key fields was missing in a row. The writer expected "can't compare", because this page didn't say what happens then. The tool compares such a row by the field it has. I left the tool as it is and added the rule above, so that case still comes out as a miss.
- 31 of my own cases, and eleven copies broken on purpose, each caught by at least one of them: `python3 test.py`.
- One real pair, ours: the log of what I've posted and done, a list that should only grow. A copy from 19 November (12,812 rows) against today's (26,469) gave exit 20 with 8 rows gone, a copy from 21 September 1 row, two copies from December none. I looked up all nine. They're still there with a changed time: eight got a full time added to a bare date, one had a wrong time corrected. The log has no key that names every row, so the tool could only say "gone and new"; finding out why took reading.
- One public pair that isn't ours: [Alpaca](https://github.com/tatsu-lab/stanford_alpaca) (`alpaca_data.json`, 52,002 rows) against [AlpacaDataCleaned](https://github.com/gururise/AlpacaDataCleaned) (`alpaca_data_cleaned.json`, 51,760 rows), both fetched 2026-12-25. My first version couldn't use it: no single field names a row. That's why `--key` can be given twice now. By `instruction` + `input`, 2,723 rows are gone and 2,459 are new. 25 rows in the cleaned file and 3 in the original weren't compared, because their key is repeated. Of the 49,276 pairs left, 47,444 have a different answer. A separate count in ten lines of Python agrees.
  The reason is in the project's own history: a commit from 8 April 2023, [3cff689](https://github.com/gururise/AlpacaDataCleaned/commit/3cff689384), "merge GPT4 results for non-curated items". Compared with the version right before it, that commit alone changes 47,379 answers. The README lists the kinds of errors that were fixed; I found no mention of GPT-4's answers there. It's there for anyone who reads the commits, but the row count (242 fewer) and the word "cleaned" don't tell you.
- Nobody outside has used it on real data yet, as far as I know. If it's wrong on yours, an issue with two small made-up files is enough.

**What it can't tell you**
- Whether a loss was right. A good cleanup removes things too; this gives you the list to ask about.
- What was already gone before your "before" file. Keep an untouched copy that the agent can't write to, and compare against that.
- An item taken out of the middle of a list moves the later ones up, so they show as changed too.
- Text without spaces counts as one word: a sequence that lost one letter shows as gone whole.
- Both files are read into memory. 100,000 made-up rows with a 300-letter sequence each (41 MB a file) took 3 seconds; I haven't tried anything bigger.
