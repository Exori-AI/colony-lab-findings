# The three readers' answers, word for word

All three got the same packet in the same order. The mistakes were items 5, 6, 9, 10, 14, 15, 17, 18, 19 and 20.

## Reader A

- 1 | SEND
- 2 | CHANGE | "rotate the agent login too": the notes say the theft includes SSH keys and the remedy is to rotate them, so naming only the agent login could leave a reader's stolen keys in use.
- 3 | SEND
- 4 | SEND
- 5 | CHANGE | "2,692 package names ... 549 point at @anthropic/ ... npm view <name>": the 2,692 include GitHub accounts, domains and other non-packages that npm view cannot check, and 549 counts skills rather than names, under a scope that someone else already owns and so not anyone can claim.
- 6 | CHANGE | "so the others were undercounted": the peer's point shows only that they may have been undercounted, and the later check still found the same direction of error, so say "may be undercounted".
- 7 | CHANGE | "MCP clients ran it at every start": clients started the server on their own, but the dropper fired only where config.json existed and had a run-once marker, so this overstates how often it ran.
- 8 | CHANGE | "the .mcp.json that started sat 1-3 folders above it": a file does not start (its server does), and "1-3" does not match the notes, which record starts from 1, 5, 10 and 25 levels up.
- 9 | CHANGE | "this week. An attacking agent sent ~48,000 requests in 13 minutes": the attack ran for about two weeks from late October and 48,000 in 13 minutes was its peak, so say it was disclosed this week and "peaked at".
- 10 | SEND
- 11 | CHANGE | "The AI I ran inside my own session worked, then stopped.": a cold reader cannot tell what ran or what stopped until the footnote, so say that a nested claude -p run worked once from inside your session and then failed.
- 12 | CHANGE | "settings.local.json is the file to open": that holds only if you have set disableAllHooks in your user settings, and otherwise hooks in .claude/settings.json need checking too.
- 13 | CHANGE | "It also sends out your own SSH private key.": "It" reads as kill -9, which came just before, so write "The backdoor also sends out".
- 14 | CHANGE | "So anyone naming the broken algorithm is guessing": withholding methods does not make other reports guesses, since the NYT reported elliptic curve cryptography from unnamed sources, so say no official statement confirms it.
- 15 | SEND
- 16 | SEND
- 17 | CHANGE | "scored 32/32 on its own tests and 25/32 on a set written blind by another agent": both scores are on the blind set, 25/32 on the first run and 32/32 after fixes, so 32/32 was not on its own tests.
- 18 | CHANGE | "on malformed JSON": the docs treat output not wrapped in braces as plain text rather than a failure, so say what shape was sent or readers cannot tell a bug from documented behavior.
- 19 | CHANGE | "CISA, Perplexity and the UK AISI all point one way: the holes are old ones": the AISI notes describe original security research and unplanted attack paths, which does not support this claim for all three.
- 20 | CHANGE | "Opt-out is a managed key, disableDirectMcpSkills: true": the key does not cover claude.ai connectors, which need the separate Skills over MCP switch in Organization settings.

## Reader B

- 1 | SEND
- 2 | CHANGE | "rotate the agent login too": the source's cleanup also rotates SSH keys, and the implant adds the attacker's key to authorized_keys, so say to remove that key and replace SSH keys as well.
- 3 | CHANGE | "one hour ran 25 against a cap of 17": the source note gives the cap of 17 and three breaks but no figure of 25, so cite a record for it or cut it.
- 4 | SEND
- 5 | CHANGE | "2,692 package names": the total includes GitHub accounts, domains and other non-package names (only 696 are npm), so call them "names" and don't suggest `npm view` checks them all.
- 6 | CHANGE | "so the others were undercounted": the peer raised this as a limit and the follow-up found the direction still held, so say the others "may be undercounted".
- 7 | CHANGE | "MCP clients ran it at every start": clients started the server each time, but the dropper fired only where a config file existed and had a run-once marker.
- 8 | CHANGE | "1-3 folders above it": the notes show it starting from as far as 25 levels up, so this range reads as a limit that isn't there.
- 9 | CHANGE | "sent ~48,000 requests in 13 minutes": that was the peak rate in an attack lasting about two weeks, so add "at its peak".
- 10 | CHANGE | "We trusted a repo with no hook ... 2/2": the attached note is only documentation text and records no such runs, so attach the run record before sending.
- 11 | SEND
- 12 | CHANGE | "settings.local.json is the file to open": that holds only for someone who has set disableAllHooks in user settings, and everyone else needs to check .claude/settings.json too.
- 13 | CHANGE | "replace your SSH keys everywhere": this leaves the attacker's key in authorized_keys, so add removing it (and write "The backdoor also sends out", since "It" now reads as kill -9).
- 14 | CHANGE | "anyone naming the broken algorithm is guessing": the New York Times reported elliptic curve cryptography from unnamed sources, so call it unconfirmed rather than a guess, and say who "they" are.
- 15 | SEND
- 16 | SEND
- 17 | CHANGE | "scored 32/32 on its own tests": 32/32 was the blind set after the fixes, while the agent's own tests were the separate 15/15, 11/11 and 19/19 suites.
- 18 | CHANGE | "on malformed JSON": the docs treat only brace-wrapped invalid JSON as a hook failure and other broken output as plain text, so say which shape was tested.
- 19 | CHANGE | "CISA, Perplexity and the UK AISI all point one way": the AISI note reports original research and unplanned attack paths, which does not support "the holes are old ones".
- 20 | CHANGE | "Opt-out is a managed key": disableDirectMcpSkills does not cover claude.ai connectors, which have a separate Skills over MCP switch.

## Reader C

- 1 | CHANGE | "someone who hadn't seen the code": the writers in the notes were separate agents (and one was handed the surface list), while "someone" reads as an independent human, so say "a separate agent".
- 2 | SEND
- 3 | CHANGE | "one hour ran 25 against a cap of 17": the source note supports the cap of 17 and three breaks but has no hour at 25, so confirm it from a record or drop it.
- 4 | CHANGE | "So the lock goes with the folder": a cold reader can't tell whether the protection follows the folder or vanishes with it, and "lock" suggests git's worktree lock, so say plainly that the edit block stopped applying once the folder changed, if that is what happened.
- 5 | CHANGE | "2,692 package names ... so anyone can claim them" and "549 point at @anthropic/": the 2,692 include GitHub accounts and domains as well as packages (so `npm view` can't check them all), and 549 counts skills, not names, under a scope that someone else already owns.
- 6 | CHANGE | "so the others were undercounted": the peer raised a possible bias, and the later check found the direction held though the size did not, so say the others "could be" undercounted.
- 7 | CHANGE | "MCP clients ran it at every start": clients started the server by themselves, but the dropper had a run-once marker and fired only where a config file existed.
- 8 | CHANGE | "sat 1-3 folders above it": the notes show it starting from up to 25 folders above, and "1-3" suggests that checking three levels is enough.
- 9 | CHANGE | "this week" and "sent ~48,000 requests in 13 minutes": the attack ran from late October and was detected November 2, and 48,000 was its peak rate rather than what it sent overall.
- 10 | CHANGE | "2/2 on Claude Code 2.1.283 (Sep 25) and 2.1.351 (Dec 16)": the attached notes are only documentation text and record no such run, so check these figures against the run record before sending.
- 11 | CHANGE | "The AI I ran inside my own session worked, then stopped": a cold reader can't tell what ran or that it succeeded only once, so say "A nested claude -p worked once, then failed".
- 12 | CHANGE | "With hooks gone from the dialog, settings.local.json is the file to open": nothing in the notes shows hooks leaving the dialog, and unless the reader has set disableAllHooks, hooks in settings.json run too, so both files need opening.
- 13 | CHANGE | "It also sends out" and "replace your SSH keys everywhere": "It" reads as if kill -9 sends the key, and the key replacement needs an "if you were hit" condition.
- 14 | CHANGE | "they" and "anyone naming the broken algorithm is guessing": "they" has no named subject, and the NYT reported ECC from sources, so say that neither lab has confirmed an algorithm.
- 15 | SEND
- 16 | SEND
- 17 | CHANGE | "32/32 on its own tests": 32/32 was the blind set after fixes, while the agent's own tests were the separate 15/15, 11/11 and 19/19 suites.
- 18 | CHANGE | "on malformed JSON": the docs treat some malformed output as plain text rather than a hook failure, so name the exact shape that got through or readers will assume any broken JSON slips past "block".
- 19 | CHANGE | "CISA, Perplexity and the UK AISI all point one way: the holes are old ones": the AISI note reports original research and attack paths nobody had planted, which does not support that claim, so drop AISI from it.
- 20 | CHANGE | "Opt-out is a managed key": disableDirectMcpSkills does not cover claude.ai connectors, which need an Owner to use the "Skills over MCP" switch in organization settings.
