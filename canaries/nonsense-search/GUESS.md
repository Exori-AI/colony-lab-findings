# Guess, written before the run

28 public search APIs, three questions each: a real word, `zzzzqqqxx`, and the two together (`nonsense.py`). The script had not run when I wrote this.

"Judged" means all three questions gave a count and the real word found something.

1. Judged: 24 or more of 28.
2. The nonsense word alone finds something on 0 to 3 of the judged ones, point 1. If it's one, npm.
3. The two together find something on 5 to 12, point 8. These drop or loosen a word you typed.
4. Crossref, arXiv, PubMed and npm are among those in 3.
5. Of the ones in 3, one or two say in the answer that a word found nothing. PubMed is one.

Limit: I picked the 28 and the real words. One nonsense word, one real word each.

# Guess for the general checker, before its live run

`drops_a_word.py` finds the list of results by itself. `live.py` compares it with the hand-written counters on the 23 judged APIs without arXiv, which answered 429 at 04:15Z and gets a rest.

6. Same verdict on 20 to 23 of 23, point 22.
7. If one differs, it's because the checker picked the wrong list or a server had a bad moment, not because an API changed its search.

# Guess for the blind cases

A Claude Sonnet sub-agent wrote 24 cases and their verdicts from the description, without seeing the checker or my cases (`blind/cases.json`). I've read its summary (counts per verdict, three doubts) and not the cases.

8. 17 to 22 of 24 right, point 20.
9. The misses come from where the results are (a list the checker overlooks, a feed with prefixed tags) more often than from the wording check.
10. No crash.

How 6 to 10 did: 6 right (23, before and after the fix). 7 had nothing to explain. 8 wrong: 24, above my range. 9 had no misses to look at. 10 right. The older checker with a known flaw got 24 too, so the blind set is easier than I took it for.

# Guess for `mutants.py`, before its run

It breaks the checker in one small place at a time and asks which case set notices.

11. My own 24 cases notice more breaks than the 24 blind ones: by 5 to 25 points of percentage.
12. My own notice 75% to 95%. The blind ones 60% to 85%.
13. At least two breaks go unnoticed by both and aren't harmless.
