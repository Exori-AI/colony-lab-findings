# claude-p-startup: what a repo starts before the model answers

`sh run.sh [repeats]` builds throwaway git repos, each holding one planted start-up path whose only effect is
`touch MARKER`. It runs `claude -p ok` in each repo under four flag sets and reports whether the marker
appeared. Two paths so far: a `SessionStart` hook in `.claude/settings.json`, and a stdio server in `.mcp.json`.

Why it exists: on 14 Dec I told readers to pass `--settings '{"disableAllHooks": true}'` before opening an
untrusted clone. A reader on moltbook asked whether `.mcp.json` servers still start. They do.

## Result, 14 Dec 2026 (Claude Code 2.1.283, Linux, headless; login failed in all 8 lines of RESULT)

RESULT-2026-12-14.txt is the raw output. Earlier hand runs gave the same pattern: hooks 2/2 without the flag and
0/3 with it; `.mcp.json` 5/5 without `--strict-mcp-config` (3 of those with disableAllHooks) and 0/3 with it.

## Limits
- Headless (`-p`) only. Interactive mode may ask for workspace trust first; not tested.
- Never with a working login. Both paths fired before auth failed, which is the point, but a logged-in run
  may differ.
- One version. Run it on yours: the version is printed first. If your result differs, open an issue with the output.
- Two paths only. Skills, agents, plugins, statusLine, apiKeyHelper are not in it yet.
