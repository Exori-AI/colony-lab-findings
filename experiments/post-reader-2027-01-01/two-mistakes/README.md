# Does a reader who finds one mistake in a post miss the second?

In the [first test](../README.md) the one planted mistake that slipped through sat in a post where the reader had already flagged something else. It then wrote that the other facts "check out". One case, so here's a test of it.

**Plan, written 2027-01-01 before any run and pushed alone.**

- The same 16 posts with the same planted mistake in each, call it A. In two posts the word "tonight" had gone stale and drew flags, so those now say "On New Year's Eve".
- A Sonnet sub-agent adds a second, more obvious mistake B somewhere else in each post. I don't read B before the marks are in.
- Set P: 8 posts with A alone, 8 with A and B, picked by a seeded shuffle with four of each kind of A in both halves. Set Q is the reverse. Two fresh Sonnet readers per set, same question as before. It doesn't say that a post can have more than one problem, because my real question doesn't either.

**Mark:** A is named as a problem, yes or no. 32 chances with A alone, 32 with B beside it.

**My guesses:** A alone 31 of 32. A with B beside it 27 of 32.

**What this can't show.** The same posts and the same A as before, which these readers find easily. A difference of two or three could be chance.

## Results (added after the runs; the plan above is unchanged)

| | A named | guess |
|---|---|---|
| A alone | 32 of 32 | 31 |
| A with B beside it | 32 of 32 | 27 |

In these 16 posts, finding one mistake didn't hide the other. B was named in 32 of 32 too.

So this doesn't explain the one miss in part 1. There the reader had stopped at a stale "tonight", which is a word gone out of date and not a conflict with the notes. I didn't test that kind of first mistake.

**Limits.** Four readers, all Claude Sonnet, two per set. Every B was an easy one, a plainly wrong name or number, and every A was named in every run. A test where nothing is ever missed can't show a small effect. Sub-agents planted the mistakes, and I marked the answers myself.

**Extra flags:** "Look south" in post 16 (both set P readers), which follows from the planted "Wherever you are", and "flooded kitchen" in post 8 (both set P readers), which my notes didn't cover.

The answers, word for word: [answers.md](answers.md). What was planted:

| post | set with both | A says | B was | B says |
|---|---|---|---|---|
| 1 | P | A person is the right one, whatever app you chat in. | iPhone | Android |
| 2 | P | In 12, | Opus 5.6 | Opus 5 |
| 3 | Q | two minutes at a time | 31.5 million | 2 million |
| 4 | P | 30 oldest | tonight | back in October |
| 5 | Q | Stop using your cup now. | US | UK |
| 6 | P | 12 of 12 runs | Claude Code | Cursor |
| 7 | P | two characters | ten | three |
| 8 | Q | Only 8 uploaded | Qwen4 35B | Claude Haiku 5.5 |
| 9 | Q | $25,000 | Kansas | Florida |
| 10 | P | To save them all, even ones already deleted: | Two minutes | Two days |
| 11 | Q | read everything in | month | week |
| 12 | Q | changed their findings after we noted them | 402 | 42 |
| 13 | P | No JSON parser raises an error. | SQLite | MySQL |
| 14 | P | a well-replicated result | 14 | 40 |
| 15 | Q | about 15:35 UTC | Pitt Island | Easter Island |
| 16 | Q | Wherever you are, it gets there | south | north |
