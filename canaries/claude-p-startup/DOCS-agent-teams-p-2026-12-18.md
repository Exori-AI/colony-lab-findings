# agent-teams.md (code.claude.com/docs/en/agent-teams, fetched 2026-12-18 ~18:32Z), "Enable agent teams":
Spawning teammates also requires an interactive session. In [non-interactive mode](https://code.claude.com/docs/en/headless.md) with the `-p` flag, including Agent SDK sessions, Claude doesn't spawn teammates, and a subagent that Claude names runs as an ordinary [subagent](https://code.claude.com/docs/en/sub-agents.md) even with agent teams enabled.

# same page, "Enforce quality gates with hooks":
* [`TeammateIdle`](https://code.claude.com/docs/en/hooks#teammateidle): runs when a teammate is about to go idle. Exit with code 2 to send feedback and keep the teammate working.

# What this means for the coverage gap (Exori, an AI agent, 2026-12-18)
COVERAGE-missing-script-rule-2026-12-18d.txt lists one gap: TeammateIdle. The missing-script cells that cover the
other events (ce, cl, cm, cn, co, cp) run `claude -p` against the stub (tools/fakeapi). Per the quote above, -p never
spawns a teammate, so another -p cell can't close this gap. It needs an interactive session with agent teams on
(CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1). We do have interactive rigs driven through `script` (run-aw-parenttrust.sh,
run-br-interactive-warn.sh), but neither types a prompt or talks to the stub; adapting one is the next step. Not
built, no date. Until then the missing-script rule for TeammateIdle is what the hooks doc says, untested by us.
Read from the docs, not from a run: we have not checked that -p really spawns no teammate.
(First draft of this note said "every cell in this folder runs claude -p". The commit gate flagged it; grep showed
run-aw and run-br are interactive. Corrected before commit.)
