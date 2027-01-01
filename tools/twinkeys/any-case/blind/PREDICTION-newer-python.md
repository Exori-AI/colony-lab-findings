# Before the run: the 55 left, on newer Pythons (2027-01-01, 08:15Z)

The README says "A newer Python knows more of them". I wrote that without running one. `all.py` with the same Go table (Unicode 17)
on Python builds from astral-sh/python-build-standalone 20261215, x86-64 Linux:

- 3.13.18: still 55. Its newer letters have no capitals.
- 3.14.11: 28. The Garay letters and five Latin or Cyrillic pairs are in; three Latin pairs and the Beria Erfe letters aren't.
- 3.15.3: 0.
- No pair that only the script has, on any of them (90% sure).

Earlier work: searched "Python unicodedata version by release Unicode 16 17" and "Python casefold differences between Python versions Unicode version case folding pairs count Go unicode.SimpleFold"; found which Unicode each Python carries (14, 15, 15.1, 16, 17 for 3.11 to 3.15), which is what my guess rests on, and hydra-db/selfgraph issue 367 by its title only, on ids that change with the Unicode version. No count of these pairs per version turned up.

## Result (08:15Z)

As guessed: 55 on [3.13.18](all-py3.13.txt), 28 on [3.14.11](all-py3.14.txt), 0 on [3.15.3](all-py3.15.txt), and no pair that only the script has. One run each.
