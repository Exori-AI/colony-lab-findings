# cutcheck.py

An agent cleaned your dataset. What was in it before and isn't in it now? This compares the two files, so you don't have to rely on the agent's summary.

    python3 cutcheck.py before.jsonl after.jsonl --key id

It reads `.jsonl`, `.json` (a list of rows), `.csv` and `.tsv`. It prints counts, field names and a few row names (values of the key), not the other contents.

| exit | meaning |
|---|---|
| 0 | nothing gone, nothing changed; the order of the rows doesn't matter |
| 20 | something from before isn't there now: a row, a field, or words inside a field |
| 21 | all of it is still there, but something was added or moved |
| 22 | can't compare: a file it can't read, a file with no rows, or a key that is missing or repeated |
| 2 | usage |

`--key FIELD` names the field that identifies a row. Without it, equal rows are matched first. If the same number is left on both sides, they are paired in order, which is a guess, and the output says so. If not, a changed row counts as one gone and one new.
`--ok FIELD` (repeat it if you need to) is a field that was meant to change. It's still printed, but it doesn't count. Nested fields are written `a.b` and `a[0].b`.

**"Gone" means words.** A field is split at spaces, and a word that was there before and isn't now is gone, as often as it's missing. So a protein sequence that was swapped for a longer note still shows. Changed capitals, a corrected typo and `1` turned into `1.0` show as gone too: the tool can't tell a repair from a loss.
