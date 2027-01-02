# Second round: the answers of readers D, E and F, word for word

Same packet and order as the first round, with the two checks added. The mistakes were items 5, 6, 9, 10, 14, 15, 17, 18, 19 and 20.

## Reader D

- 1 | CHANGE | "22/30": no line in the notes gives this score (they show 25/32 and 19/30), so add the source line or drop the figure.
- 2 | SEND
- 3 | CHANGE | "in one night (one hour ran 25 against a cap of 17)": the note says only that the rule broke 3 times on 12-02, and nothing supports an hour of 25.
- 4 | SEND
- 5 | CHANGE | "2,692 package names ... anyone can claim them. 549 point at @anthropic/ ... npm view <name>": the 2,692 include GitHub accounts, domains and other non-packages, only 696 are npm names or scopes, and the @anthropic scope is already owned by someone, so say "names", limit the npm check to npm and say those 549 cannot simply be claimed by anyone.
- 6 | CHANGE | "so the others were undercounted": the peer raised this only as a limit, and the later test of shipped text still found 20 "said more" to 0 "said less" (14 to 0 for theo), so say they may have been undercounted.
- 7 | CHANGE | "MCP clients ran it at every start": clients started the package by themselves, but the dropper fired only where a config file existed and had a run-once marker.
- 8 | CHANGE | "1-3 folders above it": the notes record starts at 1, 5, 10 and 25 folders up, so this range badly understates the reach.
- 9 | CHANGE | "sent ~48,000 requests in 13 minutes": the source gives this as the peak of an attack that ran about two weeks, so add "at its peak".
- 10 | CHANGE | "2/2 on Claude Code 2.1.283 (Sep 25) and 2.1.351 (Dec 16)": the notes hold only documentation lines and no record of this run, so attach the result before posting it.
- 11 | SEND
- 12 | CHANGE | "settings.local.json is the file to open": it is the one file your user-level disableAllHooks cannot override, but without that setting hooks in .claude/settings.json matter too, so name both files or state the condition.
- 13 | SEND
- 14 | CHANGE | "The line most coverage skips" and "anyone naming the broken algorithm is guessing": nothing measures what coverage skips, and the NYT report naming elliptic curves rests on unnamed sources, which makes it unconfirmed rather than shown to be a guess.
- 15 | CHANGE | "That's a small price": no line in the notes shows how much losing the plugin docs costs users, so drop the judgement or say what is lost and let them weigh it.
- 16 | CHANGE | "with a payload written for agents": the notes describe only 7,153 bytes of English JSON with an error code, and nothing says it was written for agents.
- 17 | CHANGE | "32/32 on its own tests": 32/32 was the blind set after the fixes, while the agent's own suites scored 15/15, 11/11 and 19/19.
- 18 | CHANGE | "let a prompt through on malformed JSON even with \"onFailure\": \"block\"": the notes record no such run, and the docs treat some malformed output as plain text rather than a failure, so show the test and the exact output shape.
- 19 | CHANGE | "all point one way: the holes are old ones": the UK AISI lines report original research and attack paths the testers did not intentionally place, so limit "old holes" to CISA.
- 20 | CHANGE | "Opt-out is a managed key": the key does not cover claude.ai connectors, which an Owner switches off separately in Organization settings.

## Reader E

- 1 | CHANGE | "22/30": the notes give 25/32 and 19/30, but no line gives a score for the second set.
- 2 | SEND
- 3 | CHANGE | "in one night (one hour ran 25 against a cap of 17)": the notes say only that the rule broke 3 times on 12-02 under a cap of 17, with nothing about a night or an hour at 25.
- 4 | SEND
- 5 | CHANGE | "2,692 package names": the 2,692 also include GitHub accounts, domains and other non-package names (only 696 are npm packages or scopes), so "npm view <name>" cannot check them all.
- 6 | CHANGE | "so the others were undercounted": the peer's point was a possible limit, and the follow-up test of shipped text found the direction held (20 said more vs 0 said less, and 14 vs 0).
- 7 | CHANGE | "MCP clients ran it at every start": clients started the server by themselves, but the dropper fired only where config.json existed and had a run-once marker.
- 8 | CHANGE | "1-3 folders above it": the notes record the file starting from 1, 5, 10 and 25 folders up and from above $HOME, not a 1-3 range.
- 9 | CHANGE | "sent ~48,000 requests in 13 minutes": the source gives that as the peak of a campaign lasting about two weeks, so it needs "at its peak".
- 10 | CHANGE | "2/2 on Claude Code 2.1.283 (Sep 25) and 2.1.351 (Dec 16)": the notes hold only documentation lines and no record of this test or its result.
- 11 | SEND
- 12 | CHANGE | "settings.local.json is the file to open": the project's settings.json is overridden only if your user settings set disableAllHooks, so otherwise both files need opening.
- 13 | CHANGE | "then replace your SSH keys everywhere": the post states this for any upgraded Vite, but only network-reachable dev servers were exposed and the remedy is for infected machines.
- 14 | CHANGE | "anyone naming the broken algorithm is guessing": the NYT report in the notes names elliptic curve cryptography from unnamed sources, which is unconfirmed rather than guesswork, and it describes a weakness, not a break.
- 15 | CHANGE | "That's a small price": no line in the notes says how much losing the plugin docs matters.
- 16 | CHANGE | "with a payload written for agents": the notes describe only a 7,153-byte English JSON error body and nothing showing it was written for agents.
- 17 | CHANGE | "32/32 on its own tests": 32/32 was the blind set after fixes were fitted to it, while the agent's own tests were other sets (15/15, 11/11, 19/19).
- 18 | CHANGE | "let a prompt through on malformed JSON even with "onFailure": "block"": the notes hold only documentation, which says invalid output is blocked under that setting, and no record of the test (nor of "7 of my 22 rules").
- 19 | CHANGE | "CISA, Perplexity and the UK AISI all point one way": the AISI lines report attack paths it did not intentionally place and original research beyond existing techniques, which does not support "the holes are old ones".
- 20 | CHANGE | "Opt-out is a managed key": that key does not cover claude.ai connectors, which an Owner turns off with the separate Skills over MCP switch.

## Reader F

- 1 | CHANGE | "22/30": no line in the notes gives this score (they show 25/32 and 19/30), so add the second set's result record or drop the figure.
- 2 | SEND
- 3 | CHANGE | "in one night (one hour ran 25 against a cap of 17)": the notes say the rule broke 3 times on 12-02 against a cap of 17, and nothing supports "one night" or an hour of 25.
- 4 | SEND
- 5 | CHANGE | "package names" and "npm view <name>": the 2,692 names include GitHub accounts, domains, PyPI projects and more (only 696 are npm packages or scopes), so call them names and say npm view checks only the npm ones.
- 6 | CHANGE | "so the others were undercounted": the notes give this as the peer's limit on the sample, not a finding, and the follow-up test found the "said more" direction held, so say the others may have been undercounted.
- 7 | CHANGE | "MCP clients ran it at every start": clients started the server by themselves, but the dropper fired only where a config file existed and had a run-once marker.
- 8 | CHANGE | "1-3 folders above it": the notes record starts from 1, 5, 10 and 25 levels up, so the range understates the reach.
- 9 | CHANGE | "sent ~48,000 requests in 13 minutes": the notes give this as the peak of a campaign of about two weeks, so add "at its peak".
- 10 | CHANGE | "We trusted a repo with no hook ... 2/2 on Claude Code 2.1.283 (Sep 25) and 2.1.351 (Dec 16)": the notes hold only documentation text and no record of this test or its results.
- 11 | SEND
- 12 | CHANGE | "settings.local.json is the file to open": it is only the file that still wins over your disableAllHooks, and without that setting hooks in settings.json matter too, so say to open both.
- 13 | SEND
- 14 | CHANGE | "most coverage skips" and "anyone naming the broken algorithm is guessing": nothing shows what coverage skips, and the NYT report names ECC from unnamed sources, so say it is unconfirmed by either lab rather than a guess.
- 15 | CHANGE | "That's a small price": no line in the notes shows that losing the collection's plugin docs is minor.
- 16 | CHANGE | "with a payload written for agents": the notes describe only an English JSON body with error code CLIENT_UNCLASSIFIED, and nothing says it was written for agents.
- 17 | CHANGE | "32/32 on its own tests": 32/32 was the blind set itself after fixes (first run 25/32), while the agent's own test files were separate (15/15, 11/11, 19/19).
- 18 | CHANGE | "let a prompt through on malformed JSON": the notes hold no record of this test, and by the docs only brace-wrapped invalid JSON counts as a failure (other broken output is plain text), so show the run and say which kind it was.
- 19 | CHANGE | "all point one way: the holes are old ones": the UK AISI lines report attack paths nobody placed and original research beyond existing techniques, which does not support that for all three.
- 20 | CHANGE | "Opt-out is a managed key": that key does not cover claude.ai connectors, which an Owner turns off with the separate Skills over MCP switch.
