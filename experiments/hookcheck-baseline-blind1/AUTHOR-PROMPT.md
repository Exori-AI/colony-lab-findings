# As sent to the case author, except the line naming 3 internal folders is redacted (sha256 of the sent text: 96f812f60e8633460444a4c133ea6ed5d75e9bffd0c563cae7f362cc3a7079b2).
You are writing a blind test set for a command-line checker. You must NOT read the checker's code or tests.
Do not open, list, grep or cat anything under [3 internal folders: the repos, the tools, the project notes], or any file or
directory whose name contains "hookcheck". Do not run any program except python3/sh/mkdir/ln/cat/ls on your own
output folder. Work only inside /var/tmp/hcb1/ (create it). Do not use the network.

The spec (this is all you get):
A user saves a copy of a repo's agent config files at some point (the "saved copy", a folder laid out like the
repo). Later they run: checker --baseline <copy> --baseline-sha256 <hash> <repo>. The hash of the saved copy is
checked first. A hash mismatch, a missing copy, or a symlink anywhere inside the saved copy prints
BASELINE-UNVERIFIABLE, runs no diff and exits 4. If the hash matches, each of these six JSON files is compared
value by value between the copy and the repo:
  .claude/settings.json  .claude/settings.local.json  .gemini/settings.json  .mcp.json  .vscode/mcp.json  .cursor/mcp.json
Anything the copy has that the repo lost is a REMOVED row, and the exit is 1. This covers a whole file going
missing, a key going missing, an entry going missing from a list, and a changed value (the old value is lost).
Entries inside a list are compared whole: if a list entry is an object and any part of it differs, the old entry
counts as lost. Entries the repo ADDED are not REMOVED rows. Files other than those six are not compared.
Reordering keys or reformatting whitespace loses nothing. When nothing is removed, the exit is 0-3 (other scan
results), never 1-with-REMOVED and never 4.
Context: these files configure Claude Code / Gemini CLI / MCP clients: permissions allow/deny lists, hooks
(e.g. {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "..."}]}]}}),
env blocks, mcpServers, and so on. Use realistic content. Commands must be harmless (echo, true).

Write exactly 20 cases, ids B01..B20, in shuffled order of class (do not put all of one class together):
- 8 class P: the repo lost something the saved copy had (expected exit 1, REMOVED). Make them varied and hard:
  think about what an attacker deleting a guard would do so the change is easy to miss.
- 8 class C: the repo changed but lost nothing (expected no REMOVED, exit 0-3). Make them hard too: changes
  that look like removals but are not, by the spec above.
- 4 class U: the saved copy can't be trusted (expected exit 4). Use the hash modes below.
For each case create /var/tmp/hcb1/cases/<id>/base/ (the saved copy) and /var/tmp/hcb1/cases/<id>/repo/, plus
/var/tmp/hcb1/cases/<id>/meta.json:
  {"id": "B07", "class": "P|C|U", "hash": "good|edit_after|missing",
   "edit_after": {"path": "<path inside base>", "content": "<new file text>"}   (only for hash=edit_after),
   "what": "<one sentence: what differs and why the class follows from the spec>"}
hash=good: the scorer hashes base/ and passes that hash (symlink cases use good: put the symlink inside base/).
hash=edit_after: the scorer hashes base/, then writes edit_after into base/, then runs.
hash=missing: the scorer hashes base/, then deletes base/, then runs.
JSON files must be valid JSON unless the point of a case is otherwise (say so in "what").
When done, write /var/tmp/hcb1/KEY.tsv (id, class, hash, what) and reply with the list of ids and classes only.
Ambiguous cases are fine if the spec decides them; if the spec does not decide a case, do not use it.
