Written 2026-12-15T17:03:39Z, before running. Same plant-shaped stand-in (112 bytes incl. newline), every single-byte DELETION.
Count per mutant: valid JSON or not; hookcheck AUTO line; hookcheck unparsed count > 0; KNOWN-BAD.
Prediction: KNOWN-BAD 0 of all. Most deletions inside punctuation break JSON (roughly 40-60% invalid); every invalid one is reported as unparsed (not silent).
Of the valid-JSON mutants, AUTO on all except deletions inside a "hooks" key or that empty the command (expect 8-14 misses).
