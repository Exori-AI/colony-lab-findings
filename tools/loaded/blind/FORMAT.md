A JSON object: case name -> {"files": {path: text}, "utf16": [paths], "meant": true|false, "why": "..."}

- Paths are relative to the project folder, where the session starts. "../x.md" is outside it. "~config/CLAUDE.md" means the user's own ~/.claude/CLAUDE.md.
- Exactly one file per case holds the sentence FACT (write the word FACT; the runner puts the sentence in), or none does.
- "utf16" lists files the runner saves as UTF-16 with a mark. Leave it out if there are none.
- "meant": true if a person writing these files would expect the sentence to reach the model at the start of the session, or would want to hear that a named file is missing. false if nothing is meant to be imported.
- The runner starts the real Claude Code once per case, looks whether the sentence reached the model, and counts the case right if the hook spoke exactly when "meant" is true and the sentence did not arrive.
