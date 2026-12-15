# mcp-secret-storage: where `claude mcp add` puts the secrets you give it

`sh run.sh` runs four `claude mcp add` commands with fake values, in a temp `CLAUDE_CONFIG_DIR` and a temp git repo,
then greps for each value and prints which file holds it. It does not touch your real `~/.claude.json`.

Why it exists: Lupovis wrote (lupovis.io/blog, 14 Dec 2026, raw page read 15 Dec) that "Every harvester version reads
`~/.claude.json` and `~/.claude/.credentials.json`" in their Vite dev-server captures, and that "the main ones add" `mcp*.json`
among other paths. We wanted to know what MCP secrets sit in those files.

## Result (Claude Code 2.1.283, Linux, two runs, same answer; RESULT-run1.txt, RESULT-run2.txt)

Re-run 15 Dec 12:23Z on 2.1.347, the npm `latest` tag that day: same table, two runs (RESULT-run3-2.1.347.txt). The single-quoted
reference check below also gave the same answer on 2.1.347, for both project and local scope (n=1 each).

| command | value found in |
|---|---|
| `claude mcp add NAME -e KEY=value -- cmd` (local scope, the default) | `.claude.json`, plain text |
| `claude mcp add --transport http NAME URL -H "Authorization: Bearer value"` (local) | `.claude.json`, plain text |
| `claude mcp add -s user NAME -e KEY=value -- cmd` | `.claude.json`, plain text |
| `claude mcp add -s project NAME -e KEY=value -- cmd` | `.mcp.json` in the repo, plain text |

`.claude.json` was mode 600. The grep covers the whole temp dir; it found each value only in the file listed.

What this means:
- If `~/.claude.json` is copied, your MCP keys and headers go with it. Rotate those too, not just the Claude login.
- `-s project` writes the literal value into the repo's `.mcp.json`. The docs say to check that file into version
  control ("Check `.mcp.json` into version control so everyone on your team gets the same MCP tools and services"), so a
  key added this way ends up in git unless you catch it. This is how the scopes are documented to work, not a bug.

Fix for project scope: pass a reference, not the value. With single quotes, `-e 'KEY=${KEY}'` was stored as
`"KEY": "${KEY}"` (checked once, same version, 12-15). The docs describe `${VAR}` expansion in `.mcp.json`
(code.claude.com/docs/en/mcp, read 15 Dec 2026).

## Limits
Two versions (2.1.283 from 25 Sep, 2.1.347 from npm on 15 Dec), Linux, fake values, n=2 runs each. We did not test macOS (the docs do not say whether a keychain is
used for these values there) or what a running session does with the values. Run it on yours and open a "Canary result"
issue with the output.
