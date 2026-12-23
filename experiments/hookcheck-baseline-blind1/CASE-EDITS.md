# Edits to the author's cases (before scoring)
One edit, made before scoring: in 4 files the author's invented hook/MCP commands used paths under one internal
root folder name (none of the 3 paths exist on the box). The repo's opsec check refuses that root
name, so it was replaced with /opt/proj/ in every file, base and repo alike. No comparison changes: the same string
was replaced on both sides. The scored set is the committed set.
Note: B08's base/.gemini is a symlink to ../.claude, which resolves outside base/ and is dangling. Kept as written: by the spec any symlink in the copy is exit 4.
