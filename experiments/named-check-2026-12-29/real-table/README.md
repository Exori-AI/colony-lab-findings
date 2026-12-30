# The line on a real table: a count, no agents

Point 4 of [WHAT-TO-ASK.md](../../../WHAT-TO-ASK.md) asks for "two rows that differ only in [the parcel number], or in that and one other column". On my invented bills such rows are rare enough to name. This counts them in a real table.

**Table:** findings of the US Federal Audit Clearinghouse, [findings.csv](https://app.fac.gov/dissemination/public-data/gsa/full/findings.csv), downloaded 30 December 2026, 687,515 rows. The file is remade daily, so a later copy won't match the sum in `SHA256`.

**Samples:** three source years (2016, 2019, 2022), three seeds each. Every sample takes whole Census-era reports in a seeded order up to 2,000 rows. Pairs are compared inside a report only.

**Result** (`output.txt`): 7,931 to 447,911 pairs in a sample differ in exactly one column. In every sample at least 97% of them differ in the award number: one finding is listed once for each award it touches. The clearinghouse's [own rule](https://www.fac.gov/data/reliability/concerns/2024-02-01-duplicate-rows/) is that an award and a finding number appear only once *together*, so rows with different award numbers aren't double entries. Whether they're right in other ways, I can't say.

**Repeats that do break that rule** are in there too, 1 to 24 in a sample. That's known: the team [decided in 2024](https://github.com/GSA-TTS/FAC/issues/3696) to carry such old records over as they were, and publishes [a log](https://www.fac.gov/data/download/migration/) of them.

**What this doesn't show:** what an agent does with the line on this table. None has seen it.

`python3 slice.py findings.csv 2022 trial1`
