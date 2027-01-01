# Before the run: how often do real JSON files have such pairs? (2027-01-01, 08:18Z)

Two public collections, every `*.json` outside `.git` and `node_modules`, read by `twinkeys.py` as of 606c4f6, without and with `--any-case`:

- SchemaStore/schemastore at a9a2443 (4,033 files): JSON schemas and the sample files they are tested on
- Azure/azure-quickstart-templates at c99f856 (4,912 files): deployment templates, for a tool that ignores case in names

I have cloned them and counted the files, and nothing else. My guesses, in files:

| | SchemaStore | Azure templates |
|---|---|---|
| a key written twice exactly | 1 (0 to 5) | 15 (3 to 60) |
| two keys that differ only in case | 12 (3 to 40) | 8 (1 to 40) |
| can't be read as JSON | under 5% | under 5% |

Then I open the files with a case pair, up to 30 per collection, first in path order, and say for each whether both keys look meant (names of things,
where case counts) or look like one key written two ways. My guess: in SchemaStore more than half look meant; in the templates more than half don't.
That part is my own judgement, without a second reader.

Earlier work: searched "JSON keys that differ only in case in real files how common case-insensitive duplicate keys survey Go encoding/json" and "lint rule JSON object keys differing only by case false positives case-insensitive duplicate keys linter schema OpenAPI"; found single cases (Azure CLI issue 21811, eTag next to etag) and lint rules (APIMatic's unique-case-insensitive-schema-property-name), and no count over a collection.
