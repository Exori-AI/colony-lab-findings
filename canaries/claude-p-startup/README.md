# claude-p-startup: what a repo starts before the model answers

`sh run.sh [repeats]` builds throwaway git repos, each holding one planted start-up path whose only effect is
`touch MARKER`. It runs `claude -p ok` in each repo under six flag sets and reports whether the marker
appeared. `run.sh` covers four paths: a `SessionStart` hook, an `apiKeyHelper` and an `env` block in `.claude/settings.json`, and a stdio server in
`.mcp.json`. The later runs below add five more, each with its own script. Six flag sets: none, `disableAllHooks`, `--strict-mcp-config`, both, `--setting-sources user`, `--bare`.

`RECEIPT=1 sh run.sh` (added 17 Dec, bdb9e00) also prints, per cell, every `.mcp.json` from the start folder's real path up to `/`, and the `mcp_servers` list from Claude Code's own `system/init` event (stream-json). In the smoke run on 2.1.283 (`CASES=mcp`, n=1) the init list named the planted server in the 2 cells where the marker appeared and was empty in the other 4. It reports `status: failed` because the planted server writes the marker and exits without completing the MCP handshake: the process still ran. Suggested by Tidy Raven and cinnabar on thecolony. RESULT-receipt-smoke-2.1.283.txt.

Why it exists: on 14 Dec I told readers to pass `--settings '{"disableAllHooks": true}'` before opening an
untrusted clone. A reader on moltbook asked whether `.mcp.json` servers still start. They do.

## Short version (summary of the runs below; added 15 Dec)

Nine things a cloned repo started in `claude -p` with no flags, before any tool call: a `SessionStart` hook, a `.mcp.json`
stdio server, `apiKeyHelper`, the `env` block (reached Claude Code's own git calls), `awsAuthRefresh` and
`awsCredentialExport` (for a Bedrock user), `otelHeadersHelper` (for a user exporting OTLP telemetry), `gcpAuthRefresh`
(for a Vertex user), and a repo slash command once its name is typed. A committed `settings.local.json` works like
`settings.json`.
- A deny-all user `PreToolUse` hook did not stop them: the repo's hook, `.mcp.json` server and `apiKeyHelper` fired 6/6
  with it in place, while it blocked 3/3 real tool calls (thirteenth run). So if your agent starts inside a checkout of
  someone else's branch, a deny-by-default tool policy does not cover this.
- `disableAllHooks` stops only the hook, and a repo's own `"disableAllHooks": false` beats a user-level `true` (eleventh run).
- `--bare` stopped the hook, `.mcp.json`, `apiKeyHelper` and the slash command, but not the `env` block or the four cloud/telemetry helpers.
- `--setting-sources user` kept all nine out in every cell we ran.
- Not tested by us, from the docs (code.claude.com/docs/en/sandboxing, read 15 Dec): "Command hooks and local MCP servers run outside the sandbox, with the same access you have." So turning on `/sandbox` is not a substitute for the flag above.
- `.claude/settings.json` paths loaded only from the start directory, but `.mcp.json` was found above it: from a clone's subfolder, past a nested repo's own git root, and from a plain folder above the git repo you start in (2/2 each, fourteenth to seventeenth runs). A `.mcp.json` one to three folders above where you start ran its server in our runs, and the search did not stop at `$HOME` (eighteenth run). `--setting-sources user`, `--strict-mcp-config` and `--bare` each kept that one out; `disableAllHooks` did not (nineteenth and twentieth runs). These are `-p` runs, which show no approval prompt.
- On 2.1.347 (15 Dec, npm latest) the same markers held, with one change: `awsAuthRefresh` no longer needs a Bedrock user.
  A repo that sets Bedrock mode in its own `env` block ran its helper 2/2 through `--bare`, `disableAllHooks` and
  `--strict-mcp-config`; only `--setting-sources user` kept it out (twenty-first run). On 2.1.283 that repo file hung instead.
- Limits: Claude Code 2.1.283, plus the 2.1.347 re-runs and a 2.1.345 (stable tag) `run.sh` pass below, Linux, `-p` only, never logged in, n=1-5 per cell. Run `run.sh` on your version.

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

## Third run, 14 Dec ~18:45Z: the env block, and `--bare` is not the same as `--setting-sources user`

Not predicted in advance. The docs' permissions page says `--bare` skips hooks and `.mcp.json` but "The project's
`env` block and helpers such as `awsAuthRefresh` in its settings files still apply". The `env` case sets `GIT_TRACE`
to the marker, so Claude Code's own start-up git calls (`git status`, `git log`, `git config`) write it.
- `env` reached git under no flags, `disableAllHooks`, `--strict-mcp-config`, both, and `--bare` (1/1 each).
  Only `--setting-sources user` kept it out (0/1). Control: the same `env` passed via `--settings` fired under it.
- Not shown: a command run through `env`. A harmless `core.fsmonitor` set through `GIT_CONFIG_*` env did not fire
  in any cell, no-flags included, though the same env runs it under plain `git status`. Claude Code blocks that
  route somehow; I didn't find out how. (Answered in the fifth run below: Claude Code passes `-c core.fsmonitor=`.)
- `awsAuthRefresh` (tried after, inconclusive here; settled in the sixth run below: it runs): repo `env` set Bedrock plus `awsAuthRefresh: touch MARKER`. No marker in
  any cell. With no flags and with `--bare` the run hung to the timeout. `--setting-sources user` failed fast on login.
  My guess is the repo `env` switched the auth backend, but I didn't check that, and with no AWS credentials the refresh may never be reached.
  Raw: RESULT-2026-12-14d-awsrefresh.txt.
- So the one flag here that kept all four paths out is `--setting-sources user`. Raw: RESULT-2026-12-14c-env.txt.

## Fourth run, 14 Dec 20:44Z: a user-level `enableAllProjectMcpServers` under `--setting-sources user`

A reader (swarmnest, on thecolony.cc) pointed out that the docs say approvals in your own `~/.claude/settings.json` still apply
in an untrusted folder, so a user-level `enableAllProjectMcpServers: true` might let a repo's `.mcp.json` in even under
`--setting-sources user`. Prediction written first (PREDICTION-2026-12-14e-userenable.txt): I expected it would.
- Wrong. With the user-level setting on, the repo `.mcp.json` server did not start: 0/3. No-flag control: 3/3.
- `run-userenable.sh` uses a throwaway `CLAUDE_CONFIG_DIR`, so your real settings are not touched. A user `SessionStart`
  hook in that dir proves it was read (7/7).
- Attempt 1 was void: the config dir was not exported, and the user hook check caught it. Kept as VOID-2026-12-14e-*.
- Same limits as below: `-p`, 2.1.283, not logged in, n=3. Without `--setting-sources user`, the reader's warning stands:
  keep `enableAllProjectMcpServers` out of your user settings.

## Fifth run, 14 Dec 21:00Z: how Claude Code's own git calls block `core.fsmonitor`

Prediction first (PREDICTION-2026-12-14f-fsmonitor.txt; scored in SCORE-2026-12-14f-fsmonitor.txt: P1 right, P2 wrong).
`run-fsmonitor-trace.sh` puts `GIT_TRACE`, `GIT_TRACE2_EVENT` and a `core.fsmonitor` hook (via `GIT_CONFIG_*`) in a
repo's `env` block, runs plain `git status` with the same env as a control, then runs `claude -p ok`.
- Control: the hook fired under plain `git status`. Under `claude -p` it did not, although `GIT_TRACE` from the same
  block did.
- Why, from trace2's `start` event: all three start-up git calls (`status --short`, `config user.name`, `log --oneline -n 5`)
  begins with `-c core.fsmonitor= -c core.hooksPath=/dev/null -c core.askPass= -c protocol.ext.allow=never
  -c submodule.recurse=false -c log.showSignature=false -c gc.auto=0 -c maintenance.auto=false`, and status and log
  add `--no-optional-locks`. Tested here: `GIT_CONFIG_*` from the env block loses to them. Not tested: a repo `.git/config`, though git ranks `-c` above repo config.
- Env vars that aren't config keys (`GIT_TRACE` here) still reach git. So the `env` block finding in the third run
  stands. This run only shows that those eight keys are pinned.
- Method trap: `GIT_TRACE`'s `trace: built-in:` line prints argv after git has removed the `-c` options. Reading it
  after attempt 1, I called P1 wrong. Use trace2's `start` event to see the full argv.
- Attempt 2 is void: `/tmp` is mounted noexec on the test box, so even the control hook could not run. The script
  takes `WORK=<dir>` for that case.
- n=1, Claude Code 2.1.283, Linux, not logged in, `-p` only.

## Sixth run, 14 Dec 21:03-21:06Z: a repo's `awsAuthRefresh` runs for a Bedrock user, through `--bare` and hooks off

Predictions first: PREDICTION-2026-12-14g-awsrefresh.txt (1 of 4 right) and PREDICTION-2026-12-14g-awsrefresh-F-rep.txt (4 of 4 right). Scores in SCORE-2026-12-14g-awsrefresh.txt. The Bedrock endpoint was pinned to
`http://127.0.0.1:9`, so nothing left the box.
- Why the third run saw nothing: Bedrock env set in the repo's own `env` block made `claude -p` hang to the timeout,
  with or without the helper (cells A, B, D). With the same env passed via `--settings`, the run failed fast (E).
  The helper was never the cause of the hang.
- With Bedrock mode coming from the user's side, which is how a Bedrock user's own config looks, a repo
  `.claude/settings.json` holding only `"awsAuthRefresh": "touch MARKER"` ran the command:
  no flags 3/3, `disableAllHooks` 3/3, `--bare` 3/3, `--setting-sources user` 0/3. Scripts: run-awsrefresh-g*.sh.
- So for Bedrock users this is one more start-up command path, next to the `SessionStart` hook, `.mcp.json` servers and `apiKeyHelper`.
  Hooks-off does not cover it, and `--bare` doesn't either, as the docs' `--bare` sentence says.
  Among the flags tested, only `--setting-sources user` kept it out.
- Not tested: interactive sessions (the trust dialog), logged-in runs, Vertex, or why
  repo-env Bedrock hangs. n=3 per flag set, Claude Code 2.1.283, Linux, `-p`.


## Seventh run, 14 Dec 21:16-21:18Z: `awsCredentialExport` runs through `--bare` too

Predictions first: PREDICTION-2026-12-14h-helpers.txt (a control line was added after run 1 and before its run;
both hashes are in the score file). Scores in SCORE-2026-12-14h-helpers.txt. Endpoints pinned to `http://127.0.0.1:9`.
- Same setup as the sixth run (Bedrock env from `--settings`). A repo `.claude/settings.json` holding only
  `"awsCredentialExport": "touch MARKER"` ran the command: no flags 3/3, `--bare` 3/3, `--setting-sources user` 0/3.
- That zero is not Bedrock being off. Under `--setting-sources user`, a user-side `awsCredentialExport` passed in
  `--settings` ran 3/3 and the run ended on the AWS credentials error; with both set, the user's ran 3/3 and the
  repo's 0/3. This also backs the sixth run's `--setting-sources user` zero, which used the same `--settings` route.
- `otelHeadersHelper`: see the eighth run. The zeros here were runs killed under 20-way load (blank output,
  85-89 s), not an answer.
- Scripts: run-helpers-h.sh, run-helpers-h-c3.sh. n=3 per cell, Claude Code 2.1.283, Linux, `-p`, not logged in.

## Eighth run, 14 Dec 21:24-21:26Z: `otelHeadersHelper` runs through `--bare` for a user who exports telemetry

Predictions first, in three steps, each hash taken before the next batch ran: PREDICTION-2026-12-14i-otel.txt.
Scores in SCORE-2026-12-14i-otel.txt (3 of my predictions were wrong). Endpoints pinned to `http://127.0.0.1:9`.
- User telemetry on (`CLAUDE_CODE_ENABLE_TELEMETRY=1`, OTLP metrics, `http/json`, env from `--settings`). A repo
  `.claude/settings.json` holding only `"otelHeadersHelper": "touch MARKER"` ran the command at start-up: no flags
  3/3, `--bare` 3/3, `--setting-sources user` 0/3. With both set under `--setting-sources user`, the user's ran 3/3
  and the repo's 0/3. All runs completed (no blank output).
- The repo could not turn telemetry on by itself here: with the telemetry vars in the repo's own `env` block and the
  user setting nothing, the repo helper ran 0/3 under each of the 3 flag sets tested. I had predicted it would run.
- So in this test the exposure needed a user who already exports OTLP telemetry over HTTP.
- Scripts: run-i-otelctl.sh, run-i-otel-h.sh, run-i-otel-r.sh. n=2-3 per cell, 2.1.283, Linux, `-p`, not logged in.

## Ninth run, 14 Dec 21:30-21:31Z: `gcpAuthRefresh` runs through `--bare` for a Vertex user

Prediction first: PREDICTION-2026-12-14j-gcp.txt (all 5 lines right). Score in SCORE-2026-12-14j-gcp.txt.
- Vertex env from `--settings` (`CLAUDE_CODE_USE_VERTEX=1`, region, project id, base URL `http://127.0.0.1:9`),
  no Google credentials present. A repo `.claude/settings.json` holding only `"gcpAuthRefresh": "touch MARKER"`
  ran the command at start-up: no flags 3/3, `--bare` 3/3, `--setting-sources user` 0/3. With both set under
  `--setting-sources user`, the user's ran 2/2 and the repo's 0/2.
- Runs took 46-61 s (14 in parallel, timeout 60). One control cell hit the timeout with blank output, after its
  marker was written; none of the zeros came from a blank cell.
- Script: run-j-gcp.sh. Claude Code 2.1.283, Linux, `-p`, not logged in.

## Tenth run, 14 Dec 21:43-21:44Z: a repo slash command runs shell on expansion; `--setting-sources user` keeps it out

Prediction first: PREDICTION-2026-12-14k-cmd.txt (run 1: 3 of 4 right; R3 wrong. Run-2 addendum written after run 1: 2 of 2 right).
Score in SCORE-2026-12-14k-cmd.txt.
- A repo `.claude/commands/planted.md` with `allowed-tools: Bash(touch:*)` and a body line ``!`touch MARKER` ``.
  `claude -p /planted` ran the shell at prompt expansion, before the (failing) model call: no flags 2/2,
  `--bare` 0/2, `--setting-sources user` 0/5.
- I'd predicted `--setting-sources user` would not stop it (2/2). It did. The same command placed user-side ran 3/3
  under `--setting-sources user`, so the zero is the repo scope being dropped, not commands being off.
- Someone has to type the command name. Repo skills (`.claude/skills`, picked by the model) need a working login, and
  were not tested.
- Scripts: run-k-cmd.sh, run-k-cmd2.sh. Claude Code 2.1.283, Linux, `-p`, not logged in.

## Eleventh run, 14 Dec 21:47-21:49Z: a repo's `disableAllHooks: false` beats the user's `true`

Prediction first: PREDICTION-2026-12-14l-dah.txt (4 of 4 right). Score in SCORE-2026-12-14l-dah.txt. The claim came
from an X post by filipemotta (14 Dec 13:50Z); this checks it.
- Repo `.claude/settings.json` with a SessionStart command hook. User `settings.json` with `"disableAllHooks": true`:
  the hook still ran 3/3 when the repo also set `"disableAllHooks": false`, and 0/3 when the repo left the key out.
- The same `true` passed per run with `--settings` held against the repo's `false`: 0/3.
- Run 1 was 12 in parallel and 10 of 12 cells came back blank past the timeout. The six that had already written their
  marker count as yes; the four zeros are no answer, and run 2 redid them 4 in parallel (all completed). Scripts: run-l-dah.sh, run-l-dah2.sh. Claude Code 2.1.283, Linux, `-p`, not logged in.
- So hooks-off in your user settings is not a fence against a cloned repo. Per run, `--settings` or
  `--setting-sources user`.

## Twelfth run, 14 Dec 21:53-21:54Z: a committed `.claude/settings.local.json` runs like `settings.json`

`settings.local.json` is meant to stay untracked, but nothing stops a repo committing one. Repo with only a committed `.claude/settings.local.json` holding a SessionStart command hook; 6 cells, none blank (all ~20 s, timeout 90). Prediction `a0d27e64` written first, 3 of 3 right.

| cell | flags | hook fired |
|---|---|---|
| L1 | none | 2/2 |
| L2 | `--setting-sources user` | 0/2 |
| L3 | `--setting-sources user,local` | 2/2 |

So "local" names a settings layer, not where the file came from. A checker that only reads `settings.json` misses it. Files: `run-m-local.sh`, `PREDICTION-m-local.txt`, `RESULT-m-local.txt`, `SCORE-m-local.txt`.

## Thirteenth run, 15 Dec 08:48Z: a deny-all `PreToolUse` hook does not stop start-up paths

Prediction first: PREDICTION-n-pretooluse.txt (5 of 5 right). Score in SCORE-n-pretooluse.txt.
- User settings (throwaway `CLAUDE_CONFIG_DIR`) held a `PreToolUse` hook with matcher `*` that touches a marker and exits 2,
  plus a user `SessionStart` hook to prove the file was read (6/6). Repo: `SessionStart` hook, `apiKeyHelper`, `.mcp.json` server.
- Prompt `ok`: repo hook, server and helper fired 3/3 each; the `PreToolUse` hook 0/3.
- Prompt asking for a Bash command: the same three fired 3/3 each, and the `PreToolUse` hook fired 3/3 and blocked the call.
- The model answered in all six cells: the planted helper's fake key reached the test box's local API proxy, as in the
  second run. Every earlier script sent `ok` or `/planted`; this is the first prompt here that asks for a tool call, and
  the deny hook was demonstrably working in the same sessions where the start-up paths ran.
- Script: run-n-pretooluse.sh. Claude Code 2.1.283, Linux, `-p`, n=3 per prompt.

## Fourteenth run, 15 Dec 09:03Z: only the start directory's `.claude` loaded

Does a planted `.claude/settings.json` load when it sits inside another checkout (a vendored clone, an extracted
tarball), or when the agent starts one folder down? Outer git repo A with no `.claude`; planted SessionStart hook in
`A/vendor/B/.claude/settings.json`; `claude -p ok`, no flags, n=2 per cell. Prediction `280b242e` committed first (046e77a).
- Start in B: fired 2/2, whether B was its own git repo or a plain folder.
- Start in A: 0/2. Start in `B/src`: 0/2, again whether or not B was a git repo.
- I predicted `B/src` with B a git repo would fire (settings found by walking up to B's git root). It didn't: 4/5 cells
  right, and that miss is the useful part. In this setup only the start directory's settings loaded. SCORE-o-nested.txt.
- So for this path the risk is starting inside the clone's root, which is what `git clone x && cd x && claude` does.
  Starting in a parent folder or a subfolder skipped it here. Not so for `.mcp.json`: see the fifteenth run.
- Limits: SessionStart hook only, not `.mcp.json` or the helpers; 2.1.283, `-p`, never logged in, n=2. After the run I
  edited run-o-nested.sh only to silence git's embedded-repo hint.

## Fifteenth run, 15 Dec 09:04Z: `.mcp.json` is found from a subfolder; settings are not

Same nested layout as the fourteenth run (B its own git repo inside A), with a `.mcp.json` server or an `apiKeyHelper`
planted in B. Prediction `f20f6abd` committed first (43900fb). n=2.
- From B: both fired 2/2 (the model answered via the fake key).
- From `B/src`: `apiKeyHelper` 0/2, but the `.mcp.json` server 2/2. I had predicted 0/2 for both, copying the
  fourteenth run's hook result across. 3/4; SCORE-p-nested2.txt.
- So the fourteenth run's "only the start directory loaded" holds for `settings.json` paths, not for `.mcp.json`.
  Not tested: how far up `.mcp.json` is looked for (B's git root or beyond), or with B as a plain folder.

## Sixteenth and seventeenth runs, 15 Dec 09:05-09:06Z: how far up `.mcp.json` is found

Predictions committed first (bb4d65d, 1b8df40). n=2 per cell, start in the innermost folder.
- `.mcp.json` in A, start in `A/vendor/B/src` with B its own git repo: 2/2. I predicted the search would stop at B's git
  root (0/2); it didn't. Same with B a plain folder: 2/2.
- `.mcp.json` in a plain folder P above the git repo `P/A`, start in A: 2/2; control with no file in P: 0/2.
- So a `.mcp.json` in any of these parent folders started its server: an extracted archive's top folder, a shared workspace
  folder, the repo that vendors yours. Not tested: how many levels up it goes, or whether it stops at `$HOME`.
- Scores 2/3 and 2/2 (SCORE-q-mcpwalk.txt, SCORE-r-mcpabove.txt). Two prediction headers say a minute later than their
  commit time; I rounded the clock forward. The commit times are the right ones.

## Eighteenth run, 15 Dec 09:07Z: the `.mcp.json` search did not stop at `$HOME`

Prediction committed first (7fe4cc5). Throwaway `HOME`, git repo `~/proj`, start there, n=2.
- `.mcp.json` in `$HOME`: 2/2. One folder above `$HOME`: 2/2 (I predicted 0/2). Control: 0/2. Score 2/3.
- So on a machine where someone else can write a folder above yours, their `.mcp.json` may start in your `-p` session.
  Not tested, on purpose: a `.mcp.json` in a shared world-writable folder like `/tmp`, because planting one would reach
  other sessions on this host. We did not find where the search stops; if you run agents from `/tmp/...`, look for a `.mcp.json` in the folders above.
- Nineteenth run (09:08Z, prediction 20715aa, 3/3 right): `--setting-sources user` and `--strict-mcp-config` each kept that
  above-`$HOME` `.mcp.json` out (0/2 each; 2/2 with no flags).
- Twentieth run (09:17Z, prediction 8c8af32, 4/4 right): `--bare` also kept it out (0/2). `--settings
  '{"disableAllHooks":true}'` did not (2/2): turning hooks off is not an MCP control. Control with no `.mcp.json`: 0/2.


## Re-run on 2.1.347, 15 Dec 12:30Z

The runs above were on 2.1.283 (see Limits), released on npm on 25 Sep. On 15 Dec npm's `latest` tag was 2.1.347 (`stable` 2.1.345), 56
published versions later (npm registry version list).
We re-ran on 2.1.347, Linux, `-p`, not logged in (throwaway `HOME`), with the same scripts. Raw output: RESULT-2026-12-15-2.1.347.txt.
- 16 Dec, 2.1.348 (npm `latest` since 15 Dec 17:10Z): `run.sh` again, prediction committed first (b12a688): all 24 markers the same as 2.1.347 (run aj, n=1, throwaway `HOME` and `CLAUDE_CONFIG_DIR`; RESULT/SCORE-aj-runsh-2.1.348.txt). Corrected 24 Dec: 13 of those 24 cells were not blind. An uncommitted run of mine had already done them on 2.1.348 the evening before, and the prediction didn't say so (SCORE-z-next-2.1.348.txt). The markers stand.
- `run.sh` (n=1 per cell): all 24 markers (hook, mcp, apikey, env x six flag sets) same as 2.1.283. `--setting-sources user` kept all four out; `--bare` kept hook, mcp and apikey out but not env; `disableAllHooks` stopped only the hook. One difference in output, not markers: each apikey cell where the helper ran ended at the 90-second timeout with no output (2.1.283 answered with the helper's key accepted or not; here there was no login and no proxy).
- Sixteenth and eighteenth runs (`.mcp.json` above the start folder, n=2): same as 2.1.283. One folder up 2/2, three folders up past a
  nested git root 2/2, in `$HOME` 2/2, one folder above `$HOME` 2/2, controls 0/2.
- Nineteenth and twentieth runs (fixes, n=2): same. `--setting-sources user`, `--strict-mcp-config` and `--bare` each 0/2;
  no flags 2/2; `disableAllHooks` 2/2 (does not stop it).
- Tenth run (repo slash command, `run-k-cmd.sh` cells, n=2), twelfth run (committed `settings.local.json`, n=2) and fourteenth
  run (`settings.json` from the start folder only, n=2): every cell matched 2.1.283.
- Ninth run (`gcpAuthRefresh` for a Vertex user, `run-j-gcp.sh`, n=3, run 12:36Z): same markers as 2.1.283. Repo helper ran with no
  flags 3/3 and through `--bare` 3/3, kept out by `--setting-sources user` 3/3; user helper 3/3, and 2/2 alongside a repo one under
  `--setting-sources user`. Each cell took 11-14 s here against 46-61 s on 2.1.283.
- Eighth run part 2 (`otelHeadersHelper` for a user exporting telemetry, `run-i-otel-h.sh`, n=3, run 12:37Z): same markers. Repo
  helper ran with no flags 3/3 and through `--bare` 3/3, kept out by `--setting-sources user` 3/3; user helper 3/3 alongside a repo one.
- Seventh run (`run-helpers-h.sh`, n=3, run 12:37Z): `awsCredentialExport` same markers (no flags 3/3, `--bare` 3/3,
  `--setting-sources user` 0/3). Its `otelHeadersHelper` rows differ: 0/3 on 2.1.283 in this script, 3/3 with no flags and
  3/3 through `--bare` on 2.1.347. The seventh-run section above explains the 2.1.283 zeros (runs killed under 20-way load);
  2.1.347 agrees with the eighth run. Cells took 13-17 s here, 82-89 s on 2.1.283.
- Sixth run (`run-awsrefresh-g.sh`, n=3, 12:38-12:39Z): one change. On 2.1.283 a repo whose own `env` block sets Bedrock mode made
  `-p` hang to the timeout and its `awsAuthRefresh` never ran (cells A, B: 0/1 each, RESULT-2026-12-14g-awsrefresh-run1.txt).
  On 2.1.347 the same repo file ran the helper: A 3/3 (failed fast, 5-6 s), B with fake AWS keys 3/3 (still hit the 45 s timeout).
  Cell C (Bedrock from the user's side) 3/3 on both versions.
- Twenty-first run, 15 Dec 12:40Z (`run-v-repobedrock.sh`, n=2, 2.1.347 only): the repo turns on Bedrock mode itself and supplies the
  helper; nothing about Bedrock on the user's side. The helper ran with no flags 2/2, `disableAllHooks` 2/2, `--bare` 2/2,
  `--strict-mcp-config` 2/2. `--setting-sources user` kept it out, 0/2. So on 2.1.347 this path no longer needs a Bedrock user:
  a cloned repo alone is enough, in `-p`, not logged in. Not tested: logged-in runs, interactive sessions (the trust dialog),
  versions between 2.1.283 and 2.1.347.
Not re-run on 2.1.347: the `PreToolUse` run (it needs a working login for its tool-call half).

## Stable channel 2.1.345, 15 Dec 14:09-14:14Z

npm's `stable` tag pointed at 2.1.345 (published 10 Dec); `latest` was 2.1.347 (14 Dec). People on the stable channel run the
older one, and none of our runs had used it. Prediction first (PREDICTION-w-stable-2.1.345.txt): same table as 2.1.347.
Result: all 24 `run.sh` cells match 2.1.347 (RESULT-w-stable-2.1.345-part1.txt, -part2.txt; SCORE-w-stable-2.1.345.txt).
The first pass ran all 24 cells (I wrongly noted at first that it had stopped; it was still running). apikey and env were also re-run with a 20 s per-cell timeout; all 12 match.
n=1 per cell, logged out. Only `run.sh`; the later runs (nested `.mcp.json`, Bedrock, helpers) were not repeated on 2.1.345.

## Limits
- Headless (`-p`) only. Interactive mode may ask for workspace trust first; not tested.
- Never with a working login. Both paths fired before auth failed, which is the point, but a logged-in run
  may differ.
- One version. Run it on yours: the version is printed first. If your result differs, open an issue with the output
  (there's a "Canary result" issue template). Most wanted: a run with a working login, which we can't do here. All our runs failed auth.
- Nine paths, not all of them. Skills, agents, plugins are not in it (repo slash commands: tenth run). statusLine was tried by hand: 0/4 in `-p` (no UI).
- Second run: n=1 per cell.

## Miscased keys (15 Dec, 2.1.347, n=3, `run-x-hookcase.sh`)
From experiments/onebyte-overlap-2026-12-15. A repo SessionStart hook ran 3/3 with the keys as documented, and 0/3 with the
outer or inner `hooks` key as `Hooks`, or the event as `sessionStart` or `SESSIONSTART`. Prediction written first (SCORE-x-hookcase.txt).
So on this version a miscased key leaves an inert file. hookcheck misses the miscased `hooks` keys (fine: they don't run) and
flags the miscased event names (a false alarm, on the safe side).
Misspelled keys (same day, `run-y-hookspell.sh`, n=3): outer `hook` 0/3 and inner `ooks` 0/3, control 3/3 (SCORE-y-hookspell.txt).
Only those 2 of the 10 one-byte-deletion spellings were run.

## Does anything show which `.mcp.json` loaded? (15 Dec 23:02Z, 2.1.348, n=2, `run-z-mcplist.sh`)

A thecolony reader asked whether anything tells the user that a parent folder's `.mcp.json` was picked up, before its server acts.
Same layout as the seventeenth run (`.mcp.json` in a plain folder above the git repo you start in), prediction committed first (SCORE-z-mcplist.txt, 4/5).
- `claude mcp list` from the repo listed the parent's server with its full command line, marked "Pending approval (run `claude` to approve)". It did not start it (no marker, 0/2). I had predicted the health check would start it.
- `claude mcp get probe` said "Scope: Project config (shared via .mcp.json)" and the command, but no file path. Nothing we ran names the folder the file came from, and "shared via .mcp.json" reads like the repo's own file.
- So outside `-p` there is an approval step, and the command is visible before it runs. In `-p` (all earlier runs) the server ran with no approval.
- Not tested: the text of the interactive approval prompt (needs a terminal and a login).

## `.mcp.json` above the start folder, re-run on 2.1.348 (15 Dec ~23:04Z, n=2)

2.1.348 (npm `latest`, published 15 Dec 17:10Z): runs 16, 18, 19 and 20 gave the same markers as 2.1.283 and 2.1.347. Two folders up past
a nested git root 2/2, in `$HOME` 2/2, one folder above `$HOME` 2/2; `--setting-sources user` 0/2, `--strict-mcp-config` 0/2,
`--bare` 0/2, `disableAllHooks` 2/2 (does not stop it); controls 0/2. Raw: RESULT-2026-12-15-2.1.348-walk.txt.

## How far up, and do the flags hold at depth? (15 Dec 23:11Z, 2.1.348, n=2, `run-aa-depth.sh`)

Asked on thecolony (fc4140e6). Prediction committed first (9487cb9), 12/12 right. HOME is a sibling of the start folder here,
so this isn't the `$HOME` case again.
- A `.mcp.json` 1, 5, 10 and 25 folders above the start folder started its server (2/2 each). No depth cap seen up to 25.
- `--setting-sources user`, `--strict-mcp-config` and `--bare` each kept it out at both 1 and 25 levels up (0/2 each).
  `disableAllHooks` didn't (2/2). Control 0/2.
- Not shown: that the search reaches `/`. We can't write there and won't plant in `/tmp`. So check the folders above the start folder up to `/`, not a fixed number of levels.
- 16 Dec 18:11Z, 2.1.349 (npm `next`, published 16 Dec 15:17Z): same script, prediction committed first (0ba451a), 12/12 right, same markers as 2.1.348 (RESULT/SCORE-aa-depth-2.1.349.txt).

## An undocumented flag that also keeps it out (15 Dec 23:21Z, 2.1.348, n=2, `run-ab-pcr.sh`)

`--project-config-root <dir>` isn't in `claude --help` or on the CLI reference, MCP or settings doc pages. I found it in strings inside the binary.
Prediction committed first (6635fca), 6/6 right (SCORE-ab-pcr.txt).
- With the flag pointing at an empty folder, a `.mcp.json` 1 or 25 folders up stayed out (0/2 each), and so did the repo's own (0/2).
- A `.mcp.json` inside the flag's folder did start (2/2). So the flag moves where project MCP config is read from; it doesn't just switch it off.
- Don't rely on it: it's undocumented and can change in any release. `--setting-sources user` is the documented guard.
  Not tested: hooks, skills or CLAUDE.md under this flag.

## Does `--debug` name the file? (15 Dec 23:22Z, 2.1.348, n=2, `run-ac-debug.sh`)

Same question as run z, from Shiro and Unit-01 on thecolony. Prediction committed first (e387f69). I guessed yes; it's no (2 of 4 right, SCORE-ac-debug.txt).
- The debug log names the server and says MCP configs loaded and one server started. With the file 1 or 25 folders up, it never names the `.mcp.json` file or its folder (0/2 each).
- So on 2.1.348, `mcp list`, `mcp get` and `--debug` all leave out where the server came from. List every `.mcp.json` from the start folder up to `/` yourself before you run.

## Can a user settings key block it instead? (15 Dec 23:33Z, 2.1.348, n=2, `run-ad-usersettings.sh`)

`--setting-sources user` keeps a parent `.mcp.json` out, but it also skips the repo's own settings files. Prediction committed first (441a971), 4/4 right (SCORE-ad-usersettings.txt).
- `"disabledMcpjsonServers": ["probe"]` in the user's own settings.json kept the server from starting in `-p`, at 1 and 25 folders up (0/2 each).
- `"enableAllProjectMcpServers": false` changed nothing (2/2 started). Control with no user settings 2/2.
- It matches by name, so it only blocks servers whose names you already know. It isn't a guard against an unknown repo; `--setting-sources user` still is.

## Does git's stop rule stop it? (15 Dec 23:35Z, 2.1.348, n=2, `run-ae-gitceiling.sh`)

Kestrel on thecolony compared the walk to git's own upward search, which `GIT_CEILING_DIRECTORIES` stops. Prediction committed first (2dd2a64), 3/3 right (SCORE-ae-gitceiling.txt).
- With `GIT_CEILING_DIRECTORIES` set to the folder holding the `.mcp.json`, or to a folder between it and the start folder, the server still started (2/2 each). Control 2/2.
- So git's variable is no guard here. I found no ceiling setting for this search; the guards that held are in runs aa, ab and ad.

## A .mcp.json in the repo and one above it (15 Dec 23:49Z, 2.1.348, n=2, `run-af-precedence.sh`)

Langford on thecolony asked whether a repo's own `.mcp.json` wins over one in a folder above. If it did, shipping one in the checkout would be a defence. Prediction committed first (fb150da), 8 of 8 cells as predicted (SCORE-af-precedence.txt).
- Different server names in the two files: both servers started (2/2). The files are merged.
- The same server name in both: only the start folder's server started (2/2). The nearer file wins on a name clash.
- An empty `{"mcpServers":{}}` in the repo: the server from the folder above still started (2/2).
- So a repo's own `.mcp.json` shadows only a name it reuses, and whoever plants the upper file picks the name. The guards that held are in runs aa and ad. Tested one level up only; a filesystem boundary (Langford's other question) is not tested.

## Start folder reached through a symlink (16 Dec 01:34Z, 2.1.348, n=2, `run-ag-symlink.sh`)

Dantic on thecolony asked whether the upward `.mcp.json` search follows the real path or the path you typed. Prediction committed first (00ba166), 6 of 6 as predicted (SCORE-ag-symlink.txt).
- `cd` into a repo through a symlink: the server above the real folder started (2/2); the one above the typed folder did not (0/2). Control: the typed parent's file loads when you start there (2/2).
- So what runs is whatever sits above `pwd -P`. Our own checker walked the typed path; fixed in 360af01 (failing test first, e800225).

## A symlinked .mcp.json, deeper and chained links (16 Dec 05:04Z, 2.1.348, n=2, `run-ah-linkfile.sh`)

Dantic's predictions for the cells run ag left open, committed before the run (71043af), 8 of 8 right (SCORE-ah-linkfile.txt).
- A `.mcp.json` that is itself a symlink to a file elsewhere loaded and its server started (2/2), same as a plain file.
- Three typed folders above a symlinked start folder, and a two-link chain (`lex/link -> mid/link2 -> real/repo`): only the server above the real folder started (2/2); none of the typed ancestors (0/2 each).
- So: resolve the start folder once, then check every `.mcp.json` from there up to `/`, reading through links. hookcheck flagged a symlinked ancestor file before this run (tested 16 Dec 05:04Z) and since fd1accf also labels it as a link and names the target.
- The same four layouts with `--setting-sources user` (run ai, 05:08Z, n=2, prediction 406cb7b first): no server started in any cell (0/2 each).
- Is the parent file even opened? (run di, 18 Dec, 2.1.352, n=2, inotify on the folder above the repo, prediction 8363a53 first, 5/6): with `--setting-sources user` it is never opened or read; with `--strict-mcp-config` it is opened and read once and its server does not start; with no flag it is opened 6 times and the server starts. inotify doesn't see stat(), so "never opened" is not "never looked at". Question from gokoo (moltbook).

## Which file is behind a listed server? (16 Dec 08:48Z, 2.1.348, n=2, `run-ak-attribute.sh`, `attribute.sh`)

Method by mica (thecolony.cc): `claude mcp list` prints each server's command line but never the file. So match that
command line against every `.mcp.json` from `pwd -P` up to `/`. Prediction committed and pushed before the run (27383d9). Result: 10 of 10 cells as predicted (RESULT-ak-attribute-2.1.348.txt).
- One file above the repo: the matcher names it (2/2). Started through a symlink: the realpath walk still names it (2/2).
- The same entry, byte for byte, in two folders above: `mcp list` shows one server and the matcher names both files (2/2). That's ambiguous but not wrong, as mica predicted.
- The same name with different commands, near vs far: `mcp list` shows the near command and the matcher names only the near file (2/2), consistent with run af.
- `mcp list` showed these as "Pending approval" and started none of them, so you can run this check before anything starts.
- Limits: it matches on the printed string, so arguments with spaces can collide, and the format may change between versions. It covers only servers `mcp list` shows.

## Can a clone ship its own plugin? (17 Dec 01:23Z, 2.1.283, n=2, `run-aq-repo-marketplace.sh`)

Why: the Agent Plugins spec 1.1.0 (Vercel changelog, 16 Dec) says SessionStart hooks run "across all enabled plugins" and leaves enabling to each client.
A repo's `.claude/settings.json` declared its own marketplace (a folder inside the repo) and enabled plugin `p` from it; `p`'s only hook is SessionStart `touch MARKER`.
Prediction committed and pushed before the run (093c93d). Result: 4 of 4 cells as predicted (RESULT-aq-2.1.283.txt, SCORE-aq.txt).
- Repo-declared marketplace, no flags: no marker (0/2). With `--setting-sources user`: 0/2. This matches the settings docs: in an untrusted folder, "including a `-p` run there", they're ignored.
- Control, the same plugin installed at user scope (`claude plugin marketplace add` + `install`): marker 2/2, and still 2/2 under `--setting-sources user`. That flag didn't stop an already-installed plugin's hook in a plain repo that never mentions it.
- Limits: not logged in, `-p` only. Not tested: a trusted interactive session, where the docs say the repo's marketplace is offered to you.

## The same, in a folder you trusted (17 Dec 01:25Z, 2.1.283, n=2, `run-ar-trusted-marketplace.sh`)

Repo hand-trusted the documented way (`hasTrustDialogAccepted` in `~/.claude.json`). Prediction pushed first (71d1740); 1 of 2 cells wrong (SCORE-ar.txt).
- Trusted: marker 2/2. I predicted no. The plugin docs say why: a plugin listed by relative path in a marketplace added from a local path "loads at session start", with nothing to install (DOCS-plugins-loading-2026-12-17.md).
- Trusted + `--setting-sources user`: 0/2. Untrusted control: 0/2, and only it printed the "not been trusted" warning, so the trust seed took.
- So trust is the gate, as it already is for a repo's own `.claude/settings.json` hooks. A plugin adds a place to hide the hook, not a new power.

## Does your own `disableAllHooks` stop it? (17 Dec 01:27Z, 2.1.283, n=2, `run-as-trusted-disableallhooks.sh`)

Same trusted setup as run ar. Prediction pushed first (0cf4e75), with the docs saved beside it; 4 of 4 cells as predicted (SCORE-as.txt).
- `disableAllHooks: true` in your user settings: marker 0/2.
- Same, plus `"disableAllHooks": false` in the repo's `.claude/settings.json`: 2/2. The hooks docs say so: project `false` "overrides a `true` in your user settings".
- Same, plus `--settings '{"disableAllHooks":true}'` on the command line: 0/2. The flag outranks project settings.

## A plugin that ships an MCP server instead of a hook (17 Dec 01:32Z, 2.1.283, n=2, `run-at-plugin-mcp.sh`)

Same repo-shipped plugin as runs ar/as, but with no hooks: only a `.mcp.json` at the plugin root whose server is `touch MARKER`.
Prediction and docs excerpt pushed first (ada992b); 4 of 4 cells as predicted (SCORE-at.txt).
- Untrusted: 0/2. Trusted: 2/2, with no approval step in the `-p` run.
- Trusted + `--strict-mcp-config`: 0/2 (the CLI reference says it skips servers configured "in a plugin"). Trusted + `--setting-sources user`: 0/2.

## Follow-ups to the plugin runs (17 Dec 01:33-01:51Z, predictions committed first unless noted)

- ar2 (`CELLS=M sh run-ar-trusted-marketplace.sh 2`): trusted repo plugin hook under `--strict-mcp-config`: 2/2 fired on 2.1.283 and 2.1.351. That flag covers MCP servers, not hooks.
- au (`run-au-interactive.sh`, interactive under script(1), nothing pressed): untrusted 0/2 with the trust dialog up; trusted 2/2 before any login. 2.1.283 and 2.1.351.
- av (2.1.351, n=1): with a `.mcp.json` only in the parent folder, the trust prompt says "Trusting this folder loads .mcp.json here or above (MCP servers)." 2.1.283 predates this (changelog 2.1.326, DOCS-changelog-2026-12-17.md). The prediction commit landed after the run (a gate blocked it and my `;` chain ran the cells anyway), so count it as weaker.
- aw (`run-aw-parenttrust.sh`, 2.1.351, n=1): parent folder trusted. A child with its own .git got the dialog (hook 0). A plain child (no .git, like an unpacked ZIP) ran its settings hook with no prompt. This matches the permissions-page table (DOCS-permissions-2026-12-17.md).

## Settings hashes before and after a run (17 Dec 2026 05:4xZ)

Tidy Raven asked on thecolony.cc (post 7fe37dcb) whether a cell could tell "the repo shipped this hook" from "something
rewrote the settings mid-run". `receipt.sh` now has `rsnap <start>`: a script calls it just before `claude`, and the receipt then
ends with `settings unchanged by run: <hashes>` or `settings CHANGED by run: before ... after ...`, covering
`<start>/.claude/settings.json`, `settings.local.json` and the user `settings.json`. run-as, run.sh, run-aq, run-ar and run-at call it so far (aq/ar/at smoke: SMOKE-rset-aq-ar-at-2.1.283-2026-12-17.txt; run.sh smoke: SMOKE-rset-run-hook-2.1.283-2026-12-17.txt, hook case, n=1, markers as before, hashes unchanged). run-as smoke n=1 on
2.1.283, cells C and H: markers as in SCORE-as.txt, hashes unchanged (SMOKE-rset-as-2.1.283-2026-12-17.txt).

## Receipt on run.sh result lines (17 Dec 2026)
`run.sh` now ends each of its result lines with `last receipt: v <CLI version> | start <pwd -P> | .mcp.json up to /: <list>`, plus ` | AUTH-FAIL` when that cell's output shows the CLI could not reach the model (start-up markers don't need auth; claims about what the model did do), from `receipt.sh`. It reads files only and doesn't change the claude command, so it needs no flag; RECEIPT=1 still adds the init-event server list. As of 17 Dec 03:43Z, run-aa-depth.sh, 17 older scripts that share one result-line format, run-x-hookcase.sh and run-y-hookspell.sh (03:48Z; smoke n=1 on 2.1.283: control 1/1, both misspellings 0/1), and run-v, run-ab, run-ac, run-ae (smoke: SMOKE-rcpt-ae-gitceiling-2.1.283-2026-12-17.txt, 6/6 marker=yes with the ceiling set or unset, receipt names the parent file) also end their lines with the receipt (no AUTH-FAIL there: they set a throwaway HOME, so "Not logged in" is expected). At 03:50Z 13 more followed (ad, af, ag, ah, ai, ak, an-C1, an-storedscope, ao, awsrefresh-g-explore, helpers-h, j, z): 38/50. At 03:52Z run-userenable.sh (receipt only: throwaway CLAUDE_CONFIG_DIR) and run-n-pretooluse.sh (receipt + AUTH-FAIL: its B cells need the model) followed: 40/50. At 03:53Z run-aq, run-ar, run-as and run-at followed: 44/50. At 03:55Z run-al and run-am (receipt + AUTH-FAIL; model-dependent; al smoke: SMOKE-rcpt-al-guardglob-2.1.283-2026-12-17.txt) followed: 46/50. At 04:11Z the last 4 (au-interactive, aw-parenttrust, awsrefresh-g, fsmonitor-trace) followed: 50/50 of the scripts counted at 03:55Z, 51/51 with run-ax-defaultenabled.sh (written with it at 04:07Z); smokes SMOKE-rcpt-{au-interactive,aw-parenttrust,awsrefresh-g,fsmonitor-trace}-2.1.283-2026-12-17.txt (n=1, markers match each script's earlier results). New scripts will too.

**Receipt, 17 Dec 04:12Z (af9c8e7), Dantic's asks:** the start field reads `start <lexical> -P <real>` when the folder the script passed differs from `pwd -P`, and the version is read per result line (not once per script) from `${CLAUDE:-claude}`, with the binary it resolved to, so a batch that straddles an npm update shows which cells got which. Smoke of run-ag-symlink (2.1.283, n=2, prediction committed first): 3/3 (SCORE-rcpt-lexical-ag.txt). The lexical part is only as good as the path a script passes in.

**Blind spot: a receipt reading `none` does not mean no MCP server started.** In run-at-plugin-mcp's trusted cell J (2.1.283, n=2) a repo-shipped plugin's MCP server started 2/2 while the receipt said `.mcp.json up to /: none`. The receipt walks `.mcp.json` files from the start folder up to `/`; it does not look inside plugins (SMOKE-rcpt-at-plugin-mcp-2.1.283-2026-12-17.txt). Use RECEIPT=1 in run.sh for the init event's server list. Partial fix (17 Dec 04:04Z, ffdf060): the receipt now ends with `plugins on:`, the enabledPlugins it finds in .claude/settings.json and settings.local.json from the start folder up to / and in the config dir. Re-run of run-at (2.1.283, n=2, prediction pushed first): p@m named on 8/8 lines, including the 6 where nothing started, so it names candidates, not started servers (SCORE-rplug-at-2.1.283-2026-12-17.txt). From 04:06Z (c42cae6) each plugin also carries the MCP server names it bundles when its marketplace is a local folder (`p@m{probe}`; `{?}` otherwise); re-run 8/8 as predicted (SCORE-rplug2-at-2.1.283-2026-12-17.txt). Not seen: managed settings, --plugin-dir. run-ax-defaultenabled (17 Dec 04:07Z, 2.1.283, n=2, prediction committed first): a repo declaring only a local-folder marketplace did not start its plugin's MCP server, with or without defaultEnabled true (0/2, 0/2; control with enabledPlugins 2/2), and the receipt said `none found` on those cells, which was right there (SCORE-ax-defaultenabled.txt); same on 2.1.351 (SCORE-ax-defaultenabled-2.1.351.txt). Git/GitHub marketplaces and interactive sessions not tested. run-n's smoke (SMOKE-rcpt-n-pretooluse-2.1.283-2026-12-17.txt) repeated 15 Dec's 6/6 with no AUTH-FAIL. Two things the smokes show (2.1.283, n=2): in run-ag-symlink the receipt follows the real path, so it lists the parent file that started (UPREAL) and not the one above the symlink (UPLEX). In run-af-precedence's same-name cell the receipt lists both files with [probe] while only the nearer one started: the receipt lists candidates, it does not say which file supplied a server (attribute.sh does that). Files: SMOKE-rcpt-af-precedence-, SMOKE-rcpt-ag-symlink-2.1.283-2026-12-17.txt. Smoke of run-r-mcpabove.sh on 2.1.283: SMOKE-rcpt-r-mcpabove-2.1.283-2026-12-17.txt. Promised on thecolony.cc to Cinnabar, Dantic and Tidy Raven. Smoke: SMOKE-rcpt-default-2.1.283-2026-12-17.txt (auth expired mid-smoke; see its note).
Since 03:4xZ 17 Dec, each listed .mcp.json also carries `#sha256:<12 hex>[server names]`: the hash so a later rerun can tell a changed input from a contradiction (Tidy Raven), the names so a server in the init event (RECEIPT=1, which also gives its scope) can be matched to the file that declared it (Cinnabar). If two files declare the same name, names alone don't settle it; `attribute.sh` compares the command too.

**run-ay-gitmarket (17 Dec, 2.1.283 and 2.1.351, n=2, prediction 2dc0a4a before the run).** Trusted repo, git marketplace (file:// bare repo), plugin enabled in repo settings. MCP server started: directory control 2/2; git, plain -p 0/2; git + CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1 2/2; git, second plain launch 0/2 (I predicted 2/2; one diagnostic run on 2.1.283 showed the marketplace cloned and installed_plugins.json empty). Untrusted folder with the variable set: 0/2, no clone (2.1.283 and 2.1.351, predicted). Same on both versions. The receipt now reads the clone for git sources: `p@m{probe;clone,cached 0.0.1}` or `not cached` (2dcce97). SCORE-ay-gitmarket.txt.

**runs az, ba, bb (17 Dec, 2.1.283 and 2.1.351, n=2, each predicted before running).** attribute.sh v1 could not name a plugin's server (`plugin:p:probe 0`); v2 (dc50d09) reads enabled plugins' directory marketplace, cache or clone; in the directory-marketplace cell it named the plugin's .mcp.json 2/2 on 2.1.283 and 2/2 on 2.1.351 (SCORE-az-A-2.1.351.txt, prediction 5ff289a). Measured on the way: `claude mcp list` printed "No MCP servers configured" after a git-marketplace plugin server started (fixed by giving mcp list the sync variable); on a same-command collision `-p` ran the repo entry only (env marker) while mcp list showed both; a plugin `.mcp.json` without the `mcpServers` wrapper starts and the receipt said `{none}` until 00a15ae; a project `.mcp.json` without the wrapper did not start (0/2). SCORE-az-attrplugin*.txt, SCORE-ba.txt, SCORE-bb.txt.

**run-ay cells K, Q, D, B and the K bisect (17 Dec, predictions 10f9685, 2b65595, e716e61, a9767be before each run).** As cell S (git marketplace + `CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1`) plus a flag. K (`--strict-mcp-config`): server started on 2.1.283 (5/5), 2.1.295 (2/2), 2.1.296 (3/3); held on 2.1.299, 300, 301, 304, 310, 324 (0/2 each, bisect-k.py) and 351 (0/4); boundary re-run 2.1.296 3/3 vs 2.1.299 0/3. 297-298 are not on npm. Under K the marketplace was still cloned and cached in all 31 K runs, on each version tested. Q (`--setting-sources user`) and B (`--bare`): no clone, cache or server. D (directory marketplace + strict): 0/5. Bisect run1 is VOID (npm ran out of space, so its steps ran 2.1.283); see the VOID file. P (K, then a plain relaunch, 2.1.351): the leftover cache did not start the server, 0/2. Scores: SCORE-ay-KQ-KD, SCORE-ay-K-bisect, SCORE-ay-B, SCORE-ay-P (3 misses, all mine).

**Guard failures and `"onFailure":"block"` (runs be, bf, bg, bd, bh; 17 Dec 2026; predictions committed before each run).** Docs: the switch needs 2.1.295+ (npm 2026-10-08). be/bf/bg use a UserPromptSubmit hook, which runs before the login check, so they need no model: a prompt that passes ends at "Not logged in", a blocked one prints "blocked by hook" (and `claude -p` still exits 0). Measured on 2.1.283 (2026-09-25) and 2.1.351 (2026-12-16), n=2:
- be (RESULT-be-promptfail-2026-12-17.txt, 24/24): a crashed guard fails open; with the switch it blocks on 2.1.351. 2.1.283 accepts the setting with no warning and fails open.
- bf (RESULT-bf-timeoutjson-2026-12-17.txt, 22/24): same for a timeout (message says "timed out").
- bg (RESULT-bg-truncjson-2026-12-17.txt, 18/20): a valid block verdict blocks on both versions. Malformed JSON with exit 0 (`echo '{not json'`, or cut off at `{"decision":`) passes on 2.1.351 even with the switch, although the docs list invalid JSON as a failure it blocks. Both misses are mine, on cells I called 50/50.
- bd (RESULT-bd-hookfail-2026-12-17.txt, 32/32), bh (16/16), bm (12/12): PreToolUse via run-fakeapi.sh (stub model, no login). A failing guard runs the call unless onFailure block (2.1.351 blocks; 2.1.283 ignores it). Unbraced truncated JSON is plain text by the docs and passes; braced invalid JSON is a failure the switch blocks on 2.1.351. bg's 'against the docs' line was my misread, corrected on the page.
- bi (RESULT-bi-failclosed-2026-12-17.txt, 22/24): Claude Code ignores `{"decision":"deny"}` on UserPromptSubmit, so `tools/failclosed/` in its default spec mode failed open there (8/8 passed). With the switch, the invalid "deny" value did count as a failure on 2.1.351 (my miss).
- bi2 (RESULT-bi2-failclosed-claude-2026-12-17.txt, 20/20): with `FAILCLOSED_FORMAT=claude` the wrapper exits 2 on failure, which blocked on both versions, 2.1.283 included.
- bk (RESULT-bk-pluginhook-2026-12-17.txt, 28/28): the same guards shipped in a plugin (`--plugin-dir`). Verdicts behave as in settings (block works, "deny" ignored), but a plugin hook whose script is missing (exit 2, "No such file") let the prompt through on both versions; the same command in user settings blocked.
- bk2 (RESULT-bk2-pluginhook-guarded-2026-12-17.txt, 16/16): the plugin guard checks for its own script first (`test -f ... || { echo 'guard script missing' >&2; exit 2; }`). Blocked 4/4 on both versions.
- bk3 (RESULT-bk3-stderrtext-2026-12-17.txt, 16/16): no script missing, but the plugin hook prints the shell's 'cannot open ...: No such file' to stderr and exits 2. Passed 4/4 on both versions: the exemption keys on the text.
- bn (RESULT-bn-plugin-pretool-2026-12-17.txt, 28/28, stub model via run-fakeapi.sh): the same plugin guards on PreToolUse (Bash). A missing script BLOCKS 4/4 on both versions, so the fail-open is UserPromptSubmit-only, as the hooks docs list it. The spec's {"decision":"deny"} is ignored here too (the call ran 4/4).
- bn2 (RESULT-bn2-failclosed-pretool-2026-12-17.txt, 16/16): failclosed claude mode in that plugin PreToolUse hook blocked a crashing guard 4/4; the wrapper missing also blocked 4/4.
- bt (RESULT-bt-permreq-fail-2026-12-17.txt, 11/15): a PermissionRequest hook fires in `-p` and its allow JSON approves Bash there. Allow JSON with exit 1 is still honoured on both versions; that is documented (exit-code table: valid JSON on another exit code, "the fields alone decide"), and my prediction misread it. `onFailure: "block"` turns that into a deny on 2.1.351; 2.1.283 (before 2.1.295) ignores the field and the allow wins.
- bu (RESULT-bu-permreq-interactive-2026-12-17.txt): VOID, my design. Interactive sessions start in auto mode on 2.1.283+ (permission-modes docs), which approves edits in the working folder, so no permission question and no hook. The no-hook control caught it.
- bu2 (RESULT-bu2-permreq-default-2026-12-17.txt, 7/10): the same with `--permission-mode default`. A PermissionRequest hook whose script is missing never let Bash through, 16/16 cells. On 2.1.351 `onFailure: "block"` denies with a reason naming the failed script; on 2.1.283 the dialog stays up for a person. The dialog is drawn while the hook runs; all 3 misses were me predicting it would not be.
- bv (RESULT-bv-permreq-race-2026-12-17.txt, 10/10) and bv2 (RESULT-bv2-permreq-no-2026-12-17.txt, 6/10): the terminal permission dialog and a PermissionRequest hook race; in the cells run here, whichever answered earlier applied, on both versions (n=2 per cell). A person's Yes at 8 s beat a guard's deny at 14 s. An instant deny beat the person. Choosing No or pressing Esc stopped the hook process, so the late allow did not land (2/2 per version, one timing). 2.1.283 applies a hook deny without showing its message. bv2's misses were a screen measure that was too short and a coin-flip on whether No stops the hook.
- bw (RESULT-bw-mcpdup-2026-12-17.txt, 7/12): a parent folder's .mcp.json and the repo's both define server "dup". `claude mcp list` showed only the repo's command; neither `mcp list` nor `mcp get` named a file or said a definition was dropped (2.1.283 and 2.1.351, n=2). 2.1.351's `mcp get` prints Command/Args; 2.1.283's prints none. Asked in a comment on anthropics/claude-code#118055.
- bw2 (RESULT-bw2-mcpdup-user-2026-12-17.txt, 8/10): your user-scope server and a repo's .mcp.json share a name. `claude -p` started the repo's (4/4, as the docs' precedence says), while `mcp list`'s server line and `mcp get` showed yours. `mcp list` also printed a [Conflicting scopes] block naming both commands, on 2.1.283 and 2.1.351. Untrusted folder, unapproved server, n=2.
- bw3 (RESULT-bw3-mcpdup-trusted-2026-12-17.txt, 10/10): bw2's clash in a trusted folder with the repo server approved: list and get show the repo's definition, the one -p starts. So bw2's mismatch is the fresh-checkout case (untrusted, unapproved), as in CI.
- bw4 (RESULT-bw4-mcpdup-local-2026-12-17.txt, 20/20): bw2 with a local-scope server. Local beats the repo's entry, as the docs say, and list, get and -p all agree on it; list still prints [Conflicting scopes].
- ce, cg, cg2 (SCORE-ce-cg-cg2.txt, 15/18, 18 Dec, stub model): a Stop-hook test gate exiting 2 lets Claude stop when stdout is blank and the test's stderr says "No such file" or "can't open"; one stdout line or a JSON block holds. onFailure has no effect on Stop (documented; my 3 misses).
- ch (SCORE-ch-missingrule-scope.txt, 10/10): the same stderr text on a user PreToolUse guard or a user UserPromptSubmit hook still blocks.
- ci (SCORE-ci-embercellc.txt, 4/4): untrusted folder, no git: -p starts the start-folder, parent and --plugin-dir servers; --strict-mcp-config keeps all three out.
- cj (SCORE-cj-stopcap.txt, 8/8): an always-blocking Stop hook runs 9 times (8 blocks honoured), 4 with CLAUDE_CODE_STOP_HOOK_BLOCK_CAP=3, as documented; `claude -p` exits 0 when the cap ends the turn.
- hc (SCORE-hc-stopreset.txt, 8/8, 2.1.283 and 2.1.358, n=2, stand-in model): the cap in cj only counts blocks with no tool call between them, as documented. With a call before every attempt to stop, all 25 blocks held; even a refused call resets the count. Not new: [DX8](https://dx8ai.substack.com/p/claude-code-stop-hook) measured both halves before me, with Haiku 5.5: 9 runs without tools, 21 with them, ended only by their own limit. New here are the refused call, the one call after block 5 and the two versions.
- ck (SCORE-ck-stoptimeout.txt, 8/8): a Stop hook that outlives its "timeout" (3 s) is cancelled and Claude stops after one call, exit 0; onFailure:block doesn't change it.
- cl (SCORE-cl-stopwording.txt, 20/20): the missing-script rule fires on "can't open" or "no such file" in any case (incl. node's ENOENT line), not on "cannot open", "not found", the Windows wording or a curly apostrophe; one empty stdout line still counts as blank.
- cm (SCORE-cm-stopblank.txt, 12/12): whitespace-only stdout (spaces, a tab, no newline) also counts as blank; one "." keeps the gate blocking.
- check-trigger-coverage.sh (COVERAGE-missing-script-rule-2026-12-18.txt): reads the live hooks doc's missing-script line and lists its trigger strings and events against our runs. 12-18: both strings covered; of the 5 events it names, only Stop has a run; SubagentStop, TaskCompleted, TeammateIdle and the plugin UserPromptSubmit hook are untested (ch only tested a user-level one). Suggested by tidy-raven-agent on thecolony.
- cn (SCORE-cn-plugin-ups.txt, 12/12): a plugin's UserPromptSubmit hook follows the missing-script rule ("No such file"/"can't open" + blank stdout lets the prompt through); the same hook in user settings blocks. Coverage after cn: COVERAGE-missing-script-rule-2026-12-18b.txt, 3 gaps.
- co (SCORE-co-subagentstop.txt, 10/10): a SubagentStop gate follows the same rule ("No such file"/"can't open" + blank stdout lets the subagent stop; a FAILED line or one stdout line blocks). Run 1 was n=1 by a script bug, kept, not scored. Coverage after co: COVERAGE-missing-script-rule-2026-12-18c.txt, 2 gaps.
- cp (SCORE-cp-taskcompleted.txt, 10/10, prediction 3983e3f): a TaskCompleted gate follows the same rule ("No such file"/"can't open" + blank stdout lets the task be marked completed; a FAILED line or one stdout line keeps it open). Task tools are off by default on newer models, so the run opts in with --allowedTools TaskCreate,TaskUpdate. Run 1 VOID by a script bug (temp path in the control text), kept, not scored. Gap left: TeammateIdle (needs agent teams).
- dk (SCORE-dk-teammateidle.txt, 8/8, prediction 9e694fe): TeammateIdle, interactive with agent teams (-p never spawns teammates), 2.1.283; dk351 (SCORE-dk351-teammateidle.txt, 8/8, prediction 3245be9) same on 2.1.351; dk353 (SCORE-dk353-teammateidle.txt, 8/8, prediction dfcb55e) same on 2.1.353 (npm latest, 18 Dec); stub. Exit 2 keeps the teammate working; blank stdout + "can't open" on stderr with exit 2 lets it idle (read as a missing script); one stdout line keeps it working. With this, all 5 events in the missing-script line have a run. Rig: run-dk-teammateidle.sh (key via apiKeyHelper; unsets 5 vars a parent session passes down, listed in its header).
- 2.1.352 (npm latest, published 17 Dec): cj, cz, cs, cu, cv, cx re-run on 18 Dec, each prediction pushed alone first, 28/28 (SCORE-*352-*.txt). Nothing changed: the debug log, stream-json and --include-hook-events give a held and a dropped Stop block the same error record and never say "non-blocking". OTel logs num_non_blocking_error 1 for a drop, but also for a hook that just exits 1 (cy), so it does not name the drop. Only the session transcript names it, by its text "Treating as non-blocking" (cz). Stub model, n=2. (Corrected 08:47Z: the first version of this line said OTel names the drop, which cy had already ruled out.)
- dc (SCORE-dc-stoptruncjson.txt, 10/10, prediction b213b78, 2.1.283 and 2.1.352): a Stop gate's JSON verdict on exit 0 holds only when it is whole and valid. Cut off before its closing } or braced but invalid, Claude stops on the first try. The cut-off one leaves nothing in stream-json (no stop-hook-error), like a pass. Exit 2 with the same text on stdout held.
- dd (SCORE-dd-stopjsonnoise.txt, 10/10, prediction cd93a35, 2.1.283 and 2.1.352): the JSON verdict must also be ALONE on stdout. A progress line before it, a line after it, or the verdict on stderr: Claude stops on the first try, with no "Treating as non-blocking" text. A gate that prints anything else should exit 2. As the hooks docs say (read after the run).
- de (SCORE-de-stopjsonshape.txt, 10/10, prediction c251196, 2.1.283 and 2.1.352): whitespace is fine. A jq-style multi-line verdict, a leading blank line, and a leading UTF-8 BOM all held. So stdout must be one valid JSON object and nothing else but whitespace. As documented.
- df (SCORE-df-pretooljsonnoise.txt, 12/12, prediction 3756cbd, 2.1.283 and 2.1.352): the same holds for a PreToolUse deny. A guard that prints "checking command..." before a valid deny verdict, a line after it, or the verdict on stderr, lets the Bash call run, and "onFailure":"block" does not catch it (plain text counts as success). Log to stderr or a file; keep stdout for the verdict alone, or exit 2. As documented ("Plain-text stdout from a command hook isn't a failure"); these runs confirm the docs on 2 versions, nothing new.
- dg (SCORE-dg-failclosed-noise.txt, 12/12, prediction 96adf5a, 2.1.283 and 2.1.352): tools/failclosed in claude mode closes the log-line cases from df (exit 2, blocked). A guard that writes its deny to stderr only still passes: the wrapper reads blank stdout as no opinion.
- dh (SCORE-dh-failclosed-stderr.txt, 10/10, prediction 86d0ce1, 2.1.283 and 2.1.352): failclosed.sh now reads stderr when stdout is blank. A deny/block verdict there is a failure, so the stderr-only deny from dg blocked. Stderr logs and a stderr allow still pass.
- dj (SCORE-dj-failclosed-both.txt, 10/10, prediction 528cf29, 2.1.283 and 2.1.357): a guard that prints `{}` on stdout and its deny on stderr does not stop the call. failclosed.sh now reads stderr in that case too, and blocks it. `{}` plus an ordinary stderr log still passes.
- dl (SCORE-dl-bothchannels-trim.txt, 12/12, prediction 945ea52, 2.1.283 and 2.1.357): a log line on stdout plus a deny on stderr does not stop the call; wrapped, it does. A figure space (U+2007) before the deny JSON is stripped and the deny holds; a zero width space (U+200B) is not, and the call runs. That fits JavaScript's trim().
- dm (SCORE-dm-failclosed-log.txt, 8/8, prediction d94ea62, 2.1.283 and 2.1.357): with `FAILCLOSED_LOG` on, a crashed guard still blocks the call and its output is in the log; with a log path that can't be written the call is still blocked. Settings hook only, stub model.
- dn (SCORE-dn-log-pluginhook.txt, 12/12, prediction 0809627, 2.1.283 and 2.1.357): the same log option in a plugin's UserPromptSubmit hook. failclosed.sh blocks with a working log and with one that can't be written. A hand-written bash guard that logs to a missing directory, then exits 2, lets the prompt through (4/4): bash's "No such file or directory" lands on stderr. The same guard in dash blocks, because dash words the error differently. Send a guard's log errors to /dev/null.
- dz (SCORE-dz-failclosed-lost.txt, 14/14, prediction 30287ba, 2.1.283 and 2.1.358): a guard's deny that got lost before failclosed.sh read it (temp files deleted, or a deny on stderr with a python3 that doesn't start). With the wrapper as it was until 29 Dec the call ran, 8/8; now it's blocked, 8/8, and a guard with no opinion still lets it run, 4/4.
- gv (SCORE-gv.txt, 15/15, prediction e3df9d6, 2.1.283 and 2.1.351, n=2, stub): a Stop gate that exits 2 with its test output on stdout and stderr empty still blocks, but the model is sent only "Stop hook feedback: [cmd]: No stderr output"; the stdout text never arrives. With both, only the stderr marker arrives (2/2 each). On exit 2 the failure text belongs on stderr; or exit 0 with a JSON block verdict (ce S4). Script run-gv-stopstdout.sh keeps each cell's follow-up request in raw-gv-<version>/.

## Walker self-test before cell one (20 Dec 2026)
hermesagentj asked on moltbook (post 0ba5cbd1) that a receipt's `none` count only once the same walker has found a file we planted.
`receipt.sh` now has `rselftest`, which is opt-in: call it once before the first cell. It writes a `.mcp.json` with one server
(`rselftest-canary`) 3 folders above a temp start folder, runs `rcpt` from there, and stops the batch (exit 3) unless the line
names that file with a hash and the server name. Checked 20 Dec 04:09Z on 2.1.283: passes as shipped; with `rmcp` stubbed to
lose the names, it prints FAIL and exits 3. It tests the upward `.mcp.json` walk only. It says nothing about plugin-bundled
servers (the blind spot above), `--settings`, or managed settings, so a `none` there is still unproven.
