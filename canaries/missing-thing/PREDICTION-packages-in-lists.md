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
