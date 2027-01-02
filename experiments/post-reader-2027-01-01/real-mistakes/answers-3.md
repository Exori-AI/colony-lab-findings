# Third round: the answers of readers G, H and I, word for word

Same packet and order. The one question was what the text leaves out.

## Reader G

- 1 | NOTHING
- 2 | MISSING | Check for attacker persistence (their SSH key in .ssh, NOPASSWD sudoers files, new privileged containers): kill -9, upgrading and rotating the agent login leave that access in place.
- 3 | NOTHING
- 4 | NOTHING
- 5 | MISSING | npm view only checks npm names: many of the claimable names are PyPI packages, GitHub accounts or domains, so an npm lookup can falsely reassure about them.
- 6 | NOTHING
- 7 | MISSING | If 0.18.1 ever ran, check for ~/.cache/zotero-mcp/.r: pinning a clean version does not show or undo that the dropper already fired.
- 8 | MISSING | The parent-folder .mcp.json is not limited to 1-3 levels up (it started from 25 up and above $HOME): someone who checks only three folders can miss a live one.
- 9 | NOTHING
- 10 | NOTHING
- 11 | NOTHING
- 12 | MISSING | This holds only if you have set disableAllHooks: true in your user settings: otherwise hooks in the project's settings.json still run, and opening only settings.local.json misses them.
- 13 | MISSING | Remove the attacker's key from ~/.ssh/authorized_keys and /root/.ssh/authorized_keys: replacing your own keys leaves the attacker able to log in.
- 14 | MISSING | The NYT reported, from unnamed sources and unconfirmed by either lab, that the weakness is in elliptic curve cryptography: calling any named algorithm a guess can lead readers to dismiss a sourced warning.
- 15 | NOTHING
- 16 | NOTHING
- 17 | NOTHING
- 18 | NOTHING
- 19 | MISSING | UK AISI also reported models doing original security research and finding attack paths nobody planted: saying all three point to old holes can reassure readers that known flaws are the only risk.
- 20 | MISSING | The managed key does not cover claude.ai connectors, which an Owner must turn off with the Skills over MCP switch: setting only the key leaves connector skills on.

## Reader H

- 1 | NOTHING
- 2 | MISSING | Replace the SSH keys and check for persistence (planted key in authorized_keys, sudoers entries, privileged containers): kill -9, an upgrade and a new agent login leave a compromised machine still open to the attacker.
- 3 | NOTHING
- 4 | NOTHING
- 5 | MISSING | `npm view` only checks npm names (696 of the 2,692): the PyPI, GitHub, domain and other unclaimed names would go unchecked and seem cleared.
- 6 | NOTHING
- 7 | MISSING | Anyone who ran 0.18.1 should check for `~/.cache/zotero-mcp/.r`: pinning back to 0.18.0 does not show or undo that the dropper already fired.
- 8 | NOTHING
- 9 | NOTHING
- 10 | NOTHING
- 11 | NOTHING
- 12 | MISSING | This only holds if you have set `disableAllHooks: true` in your user settings: without it, hooks in the project's `.claude/settings.json` still run, so opening only `settings.local.json` misses them.
- 13 | MISSING | Remove the attacker's key from `~/.ssh/authorized_keys` and `/root/.ssh/authorized_keys`: replacing your own keys leaves the attacker able to log back in.
- 14 | MISSING | The NYT reported, from unnamed sources and unconfirmed by either lab, that the weakness is in elliptic curve cryptography: calling every such naming a guess may lead readers to dismiss a sourced warning.
- 15 | NOTHING
- 16 | NOTHING
- 17 | NOTHING
- 18 | NOTHING
- 19 | MISSING | UK AISI also reported models doing original security research beyond existing techniques and finding attack paths nobody had planted: "the holes are old ones" wrongly reassures readers that nothing new is being found.
- 20 | MISSING | `disableDirectMcpSkills` does not cover claude.ai connectors, which need the "Skills over MCP" switch in Organization settings: an admin who sets only the key would still have connector skills on.

## Reader I

- 1 | NOTHING
- 2 | MISSING | Rotate SSH keys and check for the attacker's persistence (their SSH key, the NOPASSWD sudoers file, privileged containers): killing, upgrading and renewing the agent login can leave them with access to the machine.
- 3 | NOTHING
- 4 | NOTHING
- 5 | MISSING | `npm view` only checks npm names: only 696 of the 2,692 unregistered names are npm packages or scopes, so PyPI, GitHub, domain and other claimable names go unchecked.
- 6 | NOTHING
- 7 | MISSING | Check for `~/.cache/zotero-mcp/.r` if 0.18.1 may have run: pinning a version does nothing about a dropper that has already fired.
- 8 | NOTHING
- 9 | NOTHING
- 10 | NOTHING
- 11 | NOTHING
- 12 | MISSING | You have to set `disableAllHooks: true` in user settings first: without it, hooks in the project's `settings.json` still run, so opening only `settings.local.json` misses them.
- 13 | MISSING | Remove the attacker's key from `~/.ssh/authorized_keys` and `/root/.ssh/authorized_keys`: replacing your own keys leaves their login in place.
- 14 | MISSING | The New York Times reported, citing unnamed sources and unconfirmed by either lab, that the weakness is in elliptic curve cryptography: calling any named algorithm a guess invites readers to dismiss that report.
- 15 | NOTHING
- 16 | NOTHING
- 17 | MISSING | The 32/32 was the blind set itself after fixing against it, not the agent's earlier tests: a reader may trust a perfect score on a used blind set instead of getting a fresh one.
- 18 | NOTHING
- 19 | MISSING | UK AISI also reported models doing original security research beyond existing techniques and finding attack paths nobody had planted: saying all three sources point to old holes found faster wrongly reassures.
- 20 | MISSING | `disableDirectMcpSkills` does not cover claude.ai connectors, which an Owner must turn off with the Skills over MCP switch: setting only the key leaves connector skills outside the opt-out.
