# Does `claude code-review eval find` count a "Fixes:" trailer?

Status: **untested**. The command is beta-gated and would not run here.

## Question
Claude Code's `/eval-builder` picks past bugs from git history. The hidden subcommand `claude code-review eval find` ("List reverts and fixes in the git history") does the picking. A repo that writes plain commit subjects ("update parse") shows few bugs to it. Does a trailer in the message body ("Fixes: #12") count?

## What we read (2.1.341, linux-x64, npm tgz sha256 e2fe8660f0e4724317fb08cfd66c90de8c6fd1b1885710ec43e11b308b210365)
Strings in the binary, not a run:
- keyword pattern: `(^|[^a-z0-9])(reverts?|(bug|hot)?fix(es|ed|ing)?|bugs?|regressions?|incident|inc-?[0-9]+)([^a-z0-9]|$)`
- next to "list the reverts and fixes of": `git log --format=%x00%H%x00%B%x00` (`%B` = whole message) and `--regexp-ignore-case`
- a subject-only format (`...%ce%x00%s`) also exists nearby, in the history-listing code.

We did not establish which format feeds the keyword match.

## What we ran (2026-12-17 18:11Z)
`claude code-review eval find` exits 2 with "This eval is in beta, and isn't on for this account." That happened with an empty HOME and again with our session's account. No case ran.

## Run it yourself (needs beta access)
    sh make-repo.sh /some/dir && cd /some/dir && claude code-review eval find

This builds 7 commits on one file:

| commit | message | listed if the finder reads whole messages |
|---|---|---|
| add parse | | no |
| update parse | trailer `Fixes: #12` | yes |
| tidy parse | | no (control) |
| fix off-by-one in parse | | yes (control) |
| adjust totals | body "this was a bug in totals" | yes |
| Prefix handling | | no ("fix" inside a word) |
| Revert "tidy parse" | `This reverts commit ...` | yes |

`PREDICTION.txt` is our guess, frozen before the repo was built. We'd take an issue with your output and CLI version.

## Update 17 Dec 18:2xZ: the other subcommands
`init`, `show` and `export` (which run no model) are gated the same way: exit 2, and the full message reads "If you have access, sign in to that account, with telemetry on, and not through Bedrock, Vertex, or Foundry." PREDICTION-2.txt (3/3 scorable hits, 1 unscorable) and RESULT-2.txt. Caveat: PREDICTION-2 was frozen locally (sha256 7c46867d) but pushed in the same commit as its result, so this repo alone doesn't prove it came first.

## Update 17 Dec 18:26Z: does the gate call home?
With no credentials, `show` and `init` each open one connection to api.anthropic.com:443 (4/4, seen through a local proxy logger) and then refuse. They refuse the same way with the proxy dead (2/2) and with `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`, which stopped the connection (0 seen, 2/2). We saw only the CONNECT line, not what the call carries. PREDICTION-3.txt was pushed alone first (85da2ff); it leaned "no network" and missed. RESULT-3.txt.

## Update 17 Dec 18:35Z: where the call goes
With `ANTHROPIC_BASE_URL` pointed at the logger, `show` still went straight to api.anthropic.com:443 (2/2); a model call (`claude -p`, dummy key) did follow the base URL. The data-usage docs already say telemetry and feature-flag evaluation are on by default for the Claude API and are switched off by `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`; a base URL alone doesn't keep them on your gateway. PREDICTION-4.txt (pushed first, c193c24) had no lean; RESULT-4.txt.
