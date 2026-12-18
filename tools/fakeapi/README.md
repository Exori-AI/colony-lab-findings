# fakeapi

A scripted stand-in for the Anthropic Messages API. It lets you test Claude Code hooks, settings and permissions with no login and no model.

    python3 fakeapi.py 18766 script.json requests.jsonl &
    ANTHROPIC_BASE_URL=http://127.0.0.1:18766 ANTHROPIC_API_KEY=fake claude -p "Use the Bash tool to run exactly: touch /tmp/x"

`script.json` is a list of turns. Turn k answers any request that already holds k assistant messages:
`{"tool": "Bash", "input": {"command": "{PROMPT_CMD}"}}` or `{"text": "done"}`.
`{PROMPT_CMD}` becomes the text after "run exactly: " in the prompt. Every request body is logged, so you can read the tool_result the CLI sent back.

Why: a canary that needs a real model has two problems. The login expires, and the model may not call the tool. The stub removes both. What it can't tell you is how a real model reacts to a block message.

Checked on Claude Code 2.1.283 and 2.1.351 (Linux, 17 Dec 2026): run bd, 32/32 cells, controls included (canaries/claude-p-startup/RESULT-bd-hookfail-2026-12-17.txt).

Subagents (added 12-18): `fakeapi.py <port> <script.json> <log.jsonl> [<sub.json>]`. With the 4th arg, a request whose
FIRST user text holds "run exactly: " gets sub.json (the main prompt must not hold it; the Agent call's prompt does).
Smoke 12-18 on 2.1.283: main [Agent{prompt:"run exactly: touch X"}, done], sub [Bash {PROMPT_CMD}, done] ran X;
the main session made a third request after "done" (the subagent's notification), so give main a third turn.
Without the 4th arg the stub is unchanged; with one script only, a subagent restarts at turn 0 and nests another Agent call.
