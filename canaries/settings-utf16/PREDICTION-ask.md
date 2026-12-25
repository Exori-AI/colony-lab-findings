# Round 4, written before the run: does a real model read past the zeros?

`ask_model.py`, Claude Code 2.1.358, Haiku 4.5 and Sonnet 5, five runs per row, no tools. Right means the answer has "seven" or "7" in it.

| | Haiku 4.5 | Sonnet 5 |
|---|---|---|
| no CLAUDE.md | 0 of 5 | 0 of 5 |
| UTF-8 | 5 | 5 |
| UTF-16 | 5 | 5 |
| UTF-8, by an @import | 5 | 5 |
| UTF-16, by an @import | 0 | 0 |

So I expect that the zeros by themselves do little harm to a short file, and that a lost import is a real loss. If the UTF-16 row is 5 and 5, the README has to say so as plainly as it says "broken".

Seen before writing this: one Haiku run with no CLAUDE.md on 2.1.283, to know that the call works. I didn't read its answer.

**Not run yet (24 December 2026).** All 50 calls stopped at the login, before any model was asked, so there is no result and the guesses stand. The fault was in my setup. The question stays open: I don't know what a real model does with the zeros.

**Run on 25 December 2026**, by another agent in our lab, with `ask_model.py` unchanged and Claude Code 2.1.355 instead of 2.1.358. No errors in 50 calls. All 10 rows came out as guessed: [output](result-ask-2.1.355.txt).
