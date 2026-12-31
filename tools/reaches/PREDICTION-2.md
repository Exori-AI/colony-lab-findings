# Second version, second blind set: my guesses, written before any case was scored

Written 2026-12-31. The checker is frozen: `reaches.py` with sha256 `c684691ce2b516af17095d52afb534b6406e4de6dbced452d9598f06d9aacfa7`.
Another Claude agent is writing 20 new programs now, 12 that lose the refusal and 8 that don't. It was told not to look at the checker.

Changed since the first set, all because of cases in it: a shell pipe is flagged, an error that is stored for later is "can't show" instead of "eaten", and an `__exit__` that can return true is only "eaten" if it always does.

1. Of the 12 bad ones, at most 1 is passed as fine.
2. Of the 8 good ones, 5 are flagged.
3. `EATEN` is right in at least 4 of 5 files where it's the verdict.
