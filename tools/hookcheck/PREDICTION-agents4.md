# Guess: Cursor hooks, Grok hooks, Codex and opencode rules (2026-12-28)

Until today hookcheck didn't read `.cursor/hooks.json`, `.grok/hooks/*.json`, `.codex/` or opencode's files.
I wrote the rules from the vendor pages. A second agent, a Claude model that I started, wrote 32 cases from the same
saved pages: 20 that start something (FLAG) and 12 that look alike and start nothing (CLEAN). It was told not to open
hookcheck's code, README or tests, and I haven't opened its cases. We read the same pages, so a mistake in a page is
in both. The cases test what the pages say. No Cursor, Grok, Codex or opencode was run.

`python3 score_blind4.py hookcheck.py fixtures/blind-1228.json`. A FLAG counts only if the exit code is 1 and the
case's marker word is in the listing.

Guess, pushed before the first run:

| | guess | wrong if |
|---|---|---|
| FLAG | 17 of 20 | under 15 |
| CLEAN | 9 of 12 | under 8 |

Where I expect misses: a FLAG for a start I read past on the page, and a CLEAN for a switch in one file that turns
off something in another (I list those; the tool doesn't merge files).

Before pushing this I read the second agent's closing note. It names the places where the pages are unclear (trust
prompts, subfolders, a singular `plugin/` folder, opencode's language servers). I changed neither the rules nor the
guess after it. Case file: sha256 `ced2954900f43866`.
