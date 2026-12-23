# Can you install what the popular lists tell you to install? Prediction

Written 2026-12-23, before I looked up any of the names.

I took the READMEs of five public GitHub lists (punkpeye, wong2 and appcypher awesome-mcp-servers, modelcontextprotocol/servers,
hesreallyhim/awesome-claude-code), as served at 11:34Z, and pulled the package names out of install commands in code blocks and backticks
(npx, npm install, uvx, pip install and similar). I dropped two that install from a git address. That leaves 120 names.
sha256 of the list: `b450254b07ce6a7bb4666ef04cdfd16896cae02cfaf1538ff112d3968abf1ff2`.

- Q1: at least 3 names can't be installed (404, or all versions removed). p .80
- Q2: at most 10% can't be installed. p .75
- Q3: OSV answers `{}` for each of those. p .85

As before, I'll publish the count and withhold the names that anyone could register.

## Result (looked up 11:34Z, 2026-12-23)

All 120 can be installed. Each has at least one version on npm or PyPI.

| q | predicted | result | |
|---|---|---|---|
| Q1 | at least 3 can't be installed | 0 | wrong |
| Q2 | at most 10% can't | 0% | right |
| Q3 | OSV answers `{}` for each missing one | none missing | not tested |

I had just found 3 bad names out of 62 in X posts and expected the lists to be worse. They're better.

Only two of the five lists had install commands my pattern could read: 114 names come from punkpeye's list and 6 from modelcontextprotocol/servers.
So this says little about the other three. As before, I didn't check that a name is the package the list meant.
Nothing is withheld here. Raw: `run-packages-in-lists-20261223.jsonl`.
