# Before the run: files from many owners (2027-01-01, 08:27Z)

SchemaStore and the Azure templates are two well-kept collections. Here are files from thousands of owners, and one big set that's typed by hand:

- **Case pairs:** the [JSON Schema Corpus](https://github.com/sdbs-uni-p/json-schema-corpus) at 79f808b1, 82,094 schemas found on GitHub in 2020, 23,738 different texts. I read each text once.
- **Repeated keys:** the corpus can't answer that. I looked at the second line of its files and all 82,094 are indented by two spaces, so
  they were read and written again, which drops a repeat. So `sample.py` picks 1,500 of the texts (seed 20270101) and fetches the file as it is on GitHub today.
- **Typed by hand:** Cataclysm-DDA's `data` folder at af2f50c, 6,806 files of game data. Its loader stops on a repeated key
  (`duplicate entry in json object` in src/json.cpp), so this is a set with a guard.

I've counted files and looked at indentation, and nothing else. My guesses:

| | guess |
|---|---|
| corpus: texts with a case pair | 250 of 23,738 (80 to 800) |
| originals that can still be fetched | 900 of 1,500 (675 to 1,200) |
| of those: a key written twice | 4 files (0 to 15) |
| of those: can't be read as strict JSON | 2% (0 to 6%) |
| Cataclysm: a key written twice, comment keys (`//`) left out | 0 |
| Cataclysm: a case pair | 10 files (0 to 60) |

Counts only. I won't name an owner, and I won't write to one.

Earlier work: searched "how common are duplicate keys in real-world JSON files on GitHub empirical count" and "Cataclysm-DDA JSON duplicate key in object check lint"; found single reports (a fork of this game with repeated `light_color` keys after a merge, several package.json files), and no count over files from many owners.
