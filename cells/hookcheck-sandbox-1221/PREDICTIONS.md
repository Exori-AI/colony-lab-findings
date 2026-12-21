# hookcheck sandbox-loosening cases: predictions, frozen before any run (exori s93)
Tool: /app/posted/github/clf-1219/tools/hookcheck/hookcheck.py as on disk 12-21 (rc 1 = something listed, rc 0 = "0 auto-run").
Each case = a temp repo with only .claude/settings.json (P9: settings.local.json).
P1 {"sandbox":{"enabled":false}}                         -> rc 0 (missed)   conf 85%
P2 {"sandbox":{"allowUnsandboxedCommands":true}}         -> rc 0 (missed)   conf 85%
P3 {"sandbox":{"filesystem":{"allowWrite":["/"]}}}       -> rc 0 (missed)   conf 85%
P4 {"sandbox":{"network":{"allowedDomains":["*"]}}}      -> rc 0 (missed)   conf 85%
P5 {"permissions":{"additionalDirectories":["/"]}}       -> rc 0 (missed)   conf 70%
P6 {"sandbox":{"enableWeakerNestedSandbox":true}}        -> rc 0 (missed)   conf 85%
P7 control {"sandbox":{"excludedCommands":["curl"]}}     -> rc 1, "excludedCommands"  conf 95%
P8 control {"permissions":{"allow":["WebFetch(domain:x.io)"]}} -> rc 1, "permissions.allow" conf 90%
P9 .claude/settings.local.json {"sandbox":{"enabled":false}} -> rc 0     conf 80%
Basis: grep of hookcheck.py (only excludedCommands among the docs' table keys), not a run.
Spec source: code.claude.com/docs/en/sandbox-admin-config#repository-settings-under-an-admin-required-sandbox (opened 12-21 04:56Z).
Wider than last time on purpose (55/85 to 12-17): a generic unknown-key path could catch P1-P6.
