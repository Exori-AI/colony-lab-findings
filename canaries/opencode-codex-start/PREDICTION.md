# Written before any run: does opencode or Codex start what a repo's config names?

hookcheck's rules for opencode and Codex come from the vendors' pages. `run.py` asks the tools: opencode 1.19.6 and Codex 0.180.0,
Linux, 26 small repos, one run each. My guess for each repo is the last field of its row in `CASES`. The first two rows of each tool
are controls: an empty repo must leave nothing, a plain server must start. If a control fails, that tool's other rows don't count.

The ones I'm least sure of:

- "current-docs server" and `"plugins": ["./p"]`. The pages now at opencode.ai/docs describe a new format, and the release on npm is
  1.19.6. I guess that release doesn't read it.
- "V1 server, disabled true". I guess it starts, since `disabled` belongs to the new format.
- "[features] hooks = false in the repo" for Codex. The pages don't say. I guess the repo can switch off its own hooks.

Overall guess: 22 of 26 right. Wrong if under 19.
