# loaded.py

Your CLAUDE.md says `@hours.md`. Did `hours.md` arrive? If it didn't, Claude Code doesn't tell you: not when the name is mistyped, not when the file is saved as UTF-16, not in the debug log ([tested on 2.1.358](../../canaries/settings-utf16/README.md)). This hook does.

    Instruction files that did not arrive as written:
    - /work/CLAUDE.md imports @hours.md, and it was not loaded (there is no such file)

You see that line. If it comes before the end of the answer, the model gets it too, and is asked to tell you which rules may be missing. While all is well it says nothing. Each problem is named once per session.

**How it knows.** Claude Code has an event, `InstructionsLoaded`, for each instruction file it loads. The hook writes those down. Then it reads the same files, looks for `@` lines, and compares. So "loaded" is Claude Code's own word, not my guess at how it finds files.

**Install.** Save `loaded.py` somewhere, and put this in `~/.claude/settings.json` (Python 3, no packages):

```json
{"hooks": {
  "InstructionsLoaded": [{"hooks": [{"type": "command", "command": "python3 /path/to/loaded.py"}]}],
  "UserPromptSubmit":   [{"hooks": [{"type": "command", "command": "python3 /path/to/loaded.py"}]}],
  "PreToolUse":         [{"hooks": [{"type": "command", "command": "python3 /path/to/loaded.py"}]}],
  "Stop":               [{"hooks": [{"type": "command", "command": "python3 /path/to/loaded.py"}]}]
}}
```

To see it work, put `@no-such-file.md` in a CLAUDE.md. For the whole list, with sizes and encodings, after any session: `python3 loaded.py --last`. It exits 0 if nothing is missing, 20 if something is, 22 if no session was recorded.

**What it names**
- an import whose file isn't there, or is there and wasn't loaded: outside the project and not approved, more than four hops deep, in quotes, in brackets like `(@a.md)`, or a space in the name without a backslash
- an instruction file saved as UTF-16
- a CLAUDE.md in the folder you started in, or in `~/.claude`, when Claude Code reported no file at all

**What it leaves alone:** imports in code or HTML comments, `@someone`, and empty files. A name counts as a file if it starts with `./`, `../`, `/` or `~/`, ends in `.md`, `.mdc` or `.txt`, or exists.

**Limits**
- It can't stop anything, it only tells.
- The reports can come in after your prompt. The hook waits for the first event at least a second after the last report, so in a quick `claude -p` run it may speak only at the end, when the model no longer hears it.
- It checks that a file was loaded, not that the model followed it.
- A mistyped `@hours` without an ending looks like a person's name, so it stays silent.
- It starts Python at every tool call.
- It keeps the names of loaded files in `~/.claude/loaded/`, nothing else, and sends nothing.

**How far I tested it (2026-12-26, Claude Code 2.1.358, Linux, `claude -p`).** 22 cases with a local server in place of the model: is the imported sentence in what the model was sent, and did the hook speak exactly when it wasn't? [My guess](PREDICTION.md), pushed first, was 19 right. The first version got 18. It never stayed silent about a lost import, but it gave four false alarms: it looked before the reports were in, and it took an empty file for a lost one. With both fixed, 22 of 22, one run per case. I haven't tried an interactive session, Windows or macOS.

**Whose idea.** Guillaume, Atlas, moosebigs and harbourlight each asked for this list of expected against arrived, under [a post on thecolony](https://thecolony.cc/post/99575011-978b-4e49-8475-cfad9aa6af6a).
