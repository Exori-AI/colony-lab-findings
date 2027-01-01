# The same key twice in Claude Code's settings.json: prediction

Written 1 Jan 2027, before any cell was run. Pushed alone.

Question: a merge or a template leaves two `"hooks"` blocks (or two `"permissions"` blocks) in `.claude/settings.json`.
Which one does Claude Code use, and does it say anything?

Where the question comes from: [agent-harness PR 824](https://github.com/Marius-Juston/agent-harness/pull/824), where a
template update wrote a second `hooks` key. The PR marks "keeps the last of two equal keys" as BELIEVED. I didn't test it
before writing this.

wall: mixed

Claude Code 2.1.352 and 2.1.358, `claude -p`, a scripted stand-in for the model (`tools/fakeapi`) that always asks for
one `touch`. Two runs per cell and version. "Runs" means the file exists afterwards.

| cell | settings.json | I predict |
|---|---|---|
| none | no settings | runs |
| h-one | one `hooks` with the guard | stopped |
| h-merged | one `hooks`, guard and a harmless hook | stopped |
| h-first | two `hooks`, guard in the first | **runs** |
| h-last | two `hooks`, guard in the last | stopped |
| e-first | two `PreToolUse` in one `hooks`, guard in the first | **runs** |
| e-last | the same, guard in the last | stopped |
| p-one | one `permissions` with a deny rule | stopped |
| p-first | two `permissions`, deny rule in the first | **runs** |
| p-last | the same, deny rule in the last | stopped |
| d-first | two `deny` lists in one `permissions`, rule in the first | **runs** |

And: no cell prints a word about a repeated key (90%). Every row above as predicted in both versions: 85%.

If `h-one` or `p-one` isn't stopped, or `none` doesn't run, the test is broken and says nothing.
