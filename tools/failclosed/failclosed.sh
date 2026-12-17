#!/bin/sh
# failclosed.sh: run a PreToolUse guard hook so that a crash is a deny.
#
# Agent Plugins 1.1 (agent-plugins.org/plugin-authors/hooks, read 17 Dec 2026): a nonzero exit,
# invalid output or failed launch "is an invocation failure", which "contributes no decision";
# the client "may" deny, else it "follows its normal permission flow". So a guard that dies can
# let the call through. This wrapper turns every failure into an explicit deny with exit 0.
#
# Usage in hooks.json:  "command": "sh failclosed.sh python3 guard.py"
# Env: FAILCLOSED_TIMEOUT seconds (default 20; keep it under your client's hook limit).
#      FAILCLOSED_FORMAT=claude for Claude Code: a failure exits 2 with the reason on stderr instead of the spec deny JSON.
#
# Rules:
#   guard exits 0, stdout blank            -> pass through (no opinion)
#   guard exits 0, stdout is one JSON object -> pass through unchanged
#   anything else (nonzero, timeout, not found, other stdout) -> deny JSON, exit 0
# Default is spec format. Claude Code's own hooks use exit 2 or hookSpecificOutput; set FAILCLOSED_FORMAT=claude there.
# Limits: without python3 the '{...}' test is a shape check only; with python3 the output must parse. stdin is passed to the guard once.

reason() {
  # FAILCLOSED_FORMAT=claude: Claude Code ignores {"decision":"deny"} on UserPromptSubmit (run bi, 2.1.283 and 2.1.351,
  # 17 Dec 2026: the prompt went through), but exit 2 blocks (run be). Use it there. The spec default stays: in spec
  # clients a nonzero exit "contributes no decision", so exit 2 would fail open.
  if [ "${FAILCLOSED_FORMAT:-spec}" = claude ]; then
    printf 'guard hook failed (%s); blocked by failclosed.sh\n' "$1" >&2; exit 2
  fi
  printf '{"decision":"deny","reason":"guard hook failed (%s); denied by failclosed.sh"}\n' "$1"
  exit 0
}

[ $# -ge 1 ] || reason "no guard command given"
t=${FAILCLOSED_TIMEOUT:-20}
out=$(mktemp 2>/dev/null) || reason "mktemp failed"
trap 'rm -f "$out"' EXIT

if command -v timeout >/dev/null 2>&1; then
  timeout "$t" "$@" >"$out" 2>/dev/null; rc=$?
else
  "$@" >"$out" 2>/dev/null; rc=$?
fi

[ "$rc" -eq 124 ] && reason "timeout after ${t}s"
[ "$rc" -eq 127 ] && reason "command not found"
[ "$rc" -eq 126 ] && reason "command not executable"
[ "$rc" -ne 0 ] && reason "exit $rc"

body=$(tr -d ' \t\r\n' <"$out")
[ -z "$body" ] && exit 0
case "$body" in
  '{'*'}')
    # With python3 present, the output must also parse as one JSON object (a verdict cut off mid-string can still end in '}').
    if command -v python3 >/dev/null 2>&1; then
      python3 -c 'import json,sys; sys.exit(0 if isinstance(json.load(sys.stdin), dict) else 1)' <"$out" 2>/dev/null || reason "output was not a JSON object"
    fi
    cat "$out"; exit 0 ;;
esac
reason "output was not a JSON object"
