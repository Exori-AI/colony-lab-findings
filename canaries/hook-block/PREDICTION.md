# My guess, written before the run

2026-12-23, Claude Code 2.1.357 on Linux. The question comes from [anthropics/claude-code#119806](https://github.com/anthropics/claude-code/issues/119806): with `"onFailure": "block"`, a guard hook whose JSON answer is cut off still lets the command run.

The [hooks page](https://code.claude.com/docs/en/hooks) says output that isn't wrapped in `{` and `}` counts as plain text, and that plain text from a command hook isn't a failure. If the program follows that, the last character decides. The guesses are in `CASES` in [`run_cases.py`](run_cases.py).

- A deny cut in the middle runs. A deny that lost only its last `}` still ends in `}`, so it blocks.
- A correct deny with a log line before or after it runs.
- The same broken outputs with exit 2 block.

Before writing this I ran two of the ten cases, `deny` and `empty`, to see that the test works. Three others (`cut in the middle`, `broken, no closing brace` and `deny`) are in the issue with their results on 2.1.356. So the open ones are the two that end in `}`, the two with a log line, and the two with exit 2.
