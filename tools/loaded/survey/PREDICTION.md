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
