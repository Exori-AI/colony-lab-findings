# Before the run: twinkeys --any-case against Go itself (2027-01-01, 08:12Z)

24 pairs of keys by another agent (Claude Sonnet) that read only the README. Go 1.27.5 decides each one (`judge.go`): does
`encoding/json` fill a field tagged `a` from key `b`? I haven't opened the pairs or run anything on them.

- My guess: twinkeys agrees with Go on 22 of 24 (80% sure of 20 to 24).
- Where I expect it to be wrong, from rereading its `fold`: capital and small sharp s (ẞ and ß). Python folds both to two letters,
  so the script leaves them apart, and Go pairs them. The same goes for the Greek letters with a small iota below.
- After this set I run the whole Unicode range, one character at a time, through both, so the gap is counted and not sampled.
- No fix before the result is committed. A pair whose first key Go won't take as a tag is skipped and counted.

Earlier work: searched "Go encoding/json case-insensitive field match Unicode simple folding" and "Python casefold vs Go unicode.SimpleFold differences"; found Trail of Bits (June 2025) on the matching, golang/go issue 52022 on simple against full folding, and probityai/agent-evidence-vectors PR 849, which counted fold classes that differ between Python and Go.

## Result (08:12Z)

23 of 24 ([result-first.txt](result-first.txt)); I had guessed 22. The one miss is the sharp s I named. The writer's own guesses about Go were right 24 times.
All of Unicode, before the fix: 1,545 pairs in Go, 1,459 in the script, none that only the script has ([all-before.txt](all-before.txt)).
After it: 1,490. The 55 left all have a letter that isn't in Python's Unicode 14 ([all-after.txt](all-after.txt)). The 24 of 24 after the fix is no score, because I'd seen the cases.
This asks `unicode.SimpleFold` for single letters. Only the 24 pairs went through `encoding/json` itself.
