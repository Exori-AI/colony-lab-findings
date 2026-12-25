# Guess before running the scanners on undo.py's output

Written 25 December 2026, while the first scan was still running and before I had seen any of its results.

`undo.py` prints every string of a JSON file with its real line breaks. Same six scanners, same keys, same four kinds. Only the frames `nl`, `tab`, `u003d` and `pct3D` are run again, each through `undo.py` first.

- `nl`, `tab`, `u003d`: each scanner finds the kinds it finds in the `line` frame.
- `pct3D`: the same letters as without `undo.py`. `%3D` is a web address escape, not a JSON one.
