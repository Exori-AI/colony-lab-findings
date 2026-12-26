# Before looking: how often does this happen outside my own cases?

Written after the plan and the script, before collecting any file. All I had seen is how many there are of some sizes.

`survey.py` takes up to 1,000 public CLAUDE.md files (the first 100 hits of code search in ten size ranges) and sends those with an import through Claude Code 2.1.358. This is not a random sample: code search picks the order, and I pick the sizes. So a number from here is about these files.

My guesses:

| | guess |
|---|---|
| files that import, outside code, a file their repo has | 12% of those read |
| of those imports, never arrive | 5% |
| files that import something their repo doesn't have | 3% of those read |
| files that are not UTF-8 | 0.2% of those read |
| `loaded.py` right about the imports of files the repo has | 95% |

- The usual loss will be an ending Claude Code doesn't import (source files like `.ts`), where the writer may have meant no more than a mention. Second a mark on the path.
- A file that isn't in the repo may well be on the writer's own disk, so that row can't say how many are really lost.
- I'll name no repo, whatever comes out.

## What came out

Collected and run on 2026-12-26, with `loaded.py` as of commit 7244900. [The counts](result.txt): 971 files picked, one dropped because GitHub cut its repo's list of files short, 970 read.

| | guess | came out |
|---|---|---|
| files that import, outside code, a file their repo has | 12% | 77 of 970, 7.9% |
| of those imports, never arrive | 5% | **0 of 91** |
| files that import something their repo doesn't have | 3% | 6 of 970, 0.6% |
| files that are not UTF-8 | 0.2% | 0 of 970 |
| `loaded.py` right about the imports of files the repo has | 95% | 91 of 91, but all 91 arrived, so it only shows no false alarm among them |

So the losses I have been writing about, a mark on the path or an ending that doesn't load, didn't turn up here at all. Most of these files import `AGENTS.md`, alone at the start of a line. With none in 77 files, up to about 4 in 100 such files could still have one, if these were a random sample, and they aren't.

The hook spoke about seven files:

- One imports `@/README.md` and `@/SPEC.md`. Both files exist, at the top of the repo, but a leading `/` means the top of the disk. **Both are really lost.** My count misses them: `targets()` in `survey.py` skips names that start with `/`. So the 0 above is about imports without one.
- One names a file that sits in another folder of the same repo.
- Two name a file the repo doesn't have, two a file outside the repo (`~/`, `../`). Those may be there on the writer's disk.
- One was a false alarm: `@/components`, a shortcut for a source folder and no import.

The counts say 7 files, the table 6, because I left the false alarm out. After this, `loaded.py` stays silent about `@/components`, and for `@/README.md` it says which file would be meant without the `/`. Both fixes are on cases I had seen.

Looked at afterwards, without a guess: in four files an import stands only inside code marks, where Claude Code didn't load it (in a list item it sometimes does, see below). Most of those lines read like a mention, not an import.

Rerun on that version, 2.1.358: [41 of 41 of my own cases](../result-after-survey.txt), both blind sets 20 of 20 and 16 of 16, and 13 of 13 and 11 of 11 with the files deleted (plus one control in each), and 25 of 25 [lines](../static/result-lines.txt). On the seven files above it now says nothing about `@/components` and names the right file for the two with a slash.

## Guess: files loaded from inside backticks (2026-12-26, before running `quoted.py`)

An `@path` in backticks can load its file when it stands in a list item ([rows](../static/result-spans.txt)). `quoted.py` picks files the same way as above, so mostly the same ones. I remember four where an import stands only in code marks, and I haven't looked at how those lines are written.

- CLAUDE.md files that name a file of their repo behind an `@` only in code or a comment: 10 of about 970.
- Of those, files where Claude Code 2.1.358 loads at least one: 2.

If it's 0, I'll say the hole is real and rare.

### What came out

[The counts](result-quoted.txt), 971 files picked again, 970 read:

| | guess | came out |
|---|---|---|
| CLAUDE.md files that name a file of their repo behind an `@` only in code or a comment | 10 | 3, with 5 names |
| of those, files where at least one is loaded | 2 | **0** |

The hole is real and rare. Even the 3 is too many: when I read them, one was a package (`@name/core`, where the repo has something called `name`) and one a line of CSS (`@import "…"`). That leaves one CLAUDE.md, which names three files, each with the backtick right behind the path. That spelling stays out.

Looked at afterwards, without a guess: the `grep` from the [README](../README.md#backticks-in-a-list) finds lines in 6 of the 970 files. All eight names in them are packages or code, none is a file. The count of loaded files covers only files of the repo, so one on the writer's own disk would be missed.
