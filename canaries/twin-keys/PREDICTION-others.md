# The same key twice in opencode's and Codex's project config: prediction

Written 1 Jan 2027, before any cell was run. Pushed alone with the script.

wall: mixed

Known before this: a repeated table in the **user's** `~/.codex/config.toml` keeps Codex from starting
([herdr 5607](https://github.com/herdrdev/herdr/issues/5607) and others), and opencode takes the second of two `model` entries
([devex 808](https://github.com/jameswlane/devex/issues/808)). I found nobody who tried a repeated table in a **repo's** `.codex/config.toml`,
trusted and not.

Each repo names one server that only leaves a file behind. File there = that copy counted. One run per cell and version,
opencode 1.x and 2.x, Codex, the newest on npm today.

| cell | config | I predict | says the key is repeated? |
|---|---|---|---|
| o-one | one `mcp` with the server | started | no |
| o-first | two `mcp`, server in the first | not started | no |
| o-last | two `mcp`, server in the last | started | no |
| o-off-on | `"enabled": false, "enabled": true` | started | no |
| o-on-off | `"enabled": true, "enabled": false` | not started | no |
| c-one | one `[mcp_servers.m]`, folder trusted | started | no |
| c-twin | two `[mcp_servers.m]`, folder trusted | not started, and Codex stops before it asks the model | **yes** |
| c-twin-untrusted | the same, folder not trusted | not started, Codex goes on | no |

For both opencode versions all five rows right: 80%. `c-twin` as written: 75%. `c-twin-untrusted` as written: 70%.

If `o-one` or `c-one` doesn't start the server, that tool's rows say nothing. A "not started" where the model was never asked
says nothing about which copy counted.
