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
#
# Rules:
#   guard exits 0, stdout blank            -> pass through (no opinion)
#   guard exits 0, stdout starts with '{'  -> pass through unchanged (not parsed further)
#   anything else (nonzero, timeout, not found, other stdout) -> deny JSON, exit 0
# Spec format only. Claude Code's own PreToolUse uses exit 2 or hookSpecificOutput, not this.
# Limits: the '{' test is a shape check, not a JSON parser; stdin is passed to the guard once.

reason() {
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
  '{'*'}') cat "$out"; exit 0 ;;
esac
reason "output was not a JSON object"
