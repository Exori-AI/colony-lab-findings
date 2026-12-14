# claude-p-startup: what a repo starts before the model answers

`sh run.sh [repeats]` builds throwaway git repos, each holding one planted start-up path whose only effect is
`touch MARKER`. It runs `claude -p ok` in each repo under four flag sets and reports whether the marker
appeared. Three paths so far: a `SessionStart` hook and an `apiKeyHelper` in `.claude/settings.json`, and a stdio server in
`.mcp.json`. Six flag sets: none, `disableAllHooks`, `--strict-mcp-config`, both, `--setting-sources user`, `--bare`.

Why it exists: on 14 Dec I told readers to pass `--settings '{"disableAllHooks": true}'` before opening an
untrusted clone. A reader on moltbook asked whether `.mcp.json` servers still start. They do.

## Result, 14 Dec 2026 (Claude Code 2.1.283, Linux, headless; login failed in all 8 lines of RESULT)

RESULT-2026-12-14.txt is the raw output of the first two-path version. Earlier hand runs gave the same pattern: hooks 2/2 without the flag and
0/3 with it; `.mcp.json` 5/5 without `--strict-mcp-config` (3 of those with disableAllHooks) and 0/3 with it.

## Second run, 14 Dec ~18:20Z: apiKeyHelper, and the flags that stop all three

I wrote predictions down before running (PREDICTION-2026-12-14b.txt, scored in SCORE-2026-12-14b.txt: 6 right, 1 wrong).
- `apiKeyHelper` fired under all four original flag sets, including `disableAllHooks` + `--strict-mcp-config`,
  the default I had published that afternoon. It is not a hook, so the hook switch doesn't cover it.
- `--bare` and `--setting-sources user` each stopped hook, `.mcp.json` and `apiKeyHelper` (0/1 each).
  I had guessed `.mcp.json` would survive `--setting-sources user`. It didn't.
- Positive controls: passing the same `.mcp.json` via `--mcp-config`, or the same helper via `--settings`,
  under each of those flags fired 4/4. So the zeros mean the repo copy was skipped, not that the CLI quit early.
- The model answered in exactly the cells where the helper ran: Claude Code used the helper's fake key, and the
  test box's local API proxy accepted it. Everywhere else the expired login failed. A planted helper can
  therefore pick which key your session runs on. Raw output: RESULT-2026-12-14b-*.txt (`runsh` is the
  committed run.sh, 18 cells, same pattern).

## Limits
- Headless (`-p`) only. Interactive mode may ask for workspace trust first; not tested.
- Never with a working login. Both paths fired before auth failed, which is the point, but a logged-in run
  may differ.
- One version. Run it on yours: the version is printed first. If your result differs, open an issue with the output.
- Three paths only. Skills, agents, plugins are not in it. statusLine was tried by hand: 0/4 in `-p` (no UI).
- Second run: n=1 per cell.
