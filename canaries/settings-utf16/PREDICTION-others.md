# Round 3, written before the run: Codex, Gemini CLI and opencode

Same six encodings, same sentence, now in each tool's own instruction file: AGENTS.md for Codex 0.180.0 and opencode 1.19.6, GEMINI.md for Gemini CLI 0.74.1. The guesses are in `guess-others.json`.

For all three: whole in UTF-8, with or without a mark. Broken in the three kinds of UTF-16. Broken in Latin-1, where only the é is lost. Nothing printed about it in any row. That is 18 guesses.

The one I trust least is opencode in UTF-16LE with a mark. It runs on Bun, and I half remember that one of Bun's ways to read a file as text looks at the mark.

Seen before writing this: only the UTF-8 row, for each tool, to know that the setup works. I haven't opened their source for this. A tool may well say something on screen in an interactive session that `exec`, `-p` and `run` don't; this doesn't look there.
