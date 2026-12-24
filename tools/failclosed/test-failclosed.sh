#!/bin/sh
# Tests for failclosed.sh. Prints PASS/FAIL per case; exit 1 on any failure.
cd "$(dirname "$0")" || exit 1
W="sh ./failclosed.sh"
fail=0
check() { # name expected-substring actual rc
  if [ "$4" -eq 0 ] && printf '%s' "$3" | grep -qF -- "$2"; then echo "PASS $1"; else echo "FAIL $1: rc=$4 out=$3"; fail=1; fi
}
o=$(echo '{}' | $W sh -c 'exit 0'); rc=$?
if [ "$rc" -eq 0 ] && [ -z "$o" ]; then echo "PASS blank-pass-through"; else echo "FAIL blank-pass-through: rc=$rc out=$o"; fail=1; fi
o=$(echo '{}' | $W sh -c 'echo "{\"decision\":\"deny\",\"reason\":\"no\"}"'); check guard-deny-kept '"reason":"no"' "$o" $?
o=$(echo '{}' | $W sh -c 'exit 1'); check nonzero-denies '"decision":"deny"' "$o" $?
o=$(echo '{}' | $W sh -c 'exit 2'); check exit2-denies 'exit 2' "$o" $?
o=$(echo '{}' | $W no-such-interpreter-xyz guard.py); check missing-interp-denies 'not found' "$o" $?
o=$(echo '{}' | FAILCLOSED_TIMEOUT=1 $W sh -c 'sleep 3'); check timeout-denies 'timeout' "$o" $?
o=$(echo '{}' | $W sh -c 'echo Traceback: boom'); check junk-stdout-denies 'not a JSON object' "$o" $?
o=$(echo '{}' | $W); check no-command-denies 'no guard command' "$o" $?
o=$(printf 'X' | $W sh -c 'read -r l; [ "$l" = X ] && echo "{\"ok\":1}"'); check stdin-reaches-guard '"ok":1' "$o" $?
o=$(echo '{}' | $W sh -c 'printf "%s" "{\"decision\":"'); check truncated-json-denies 'not a JSON object' "$o" $?
if command -v python3 >/dev/null 2>&1; then
  o=$(echo '{}' | $W sh -c 'printf "%s" "{\"reason\":\"a}"'); check cut-in-string-denies 'not a JSON object' "$o" $?
else echo "SKIP cut-in-string-denies (no python3)"; fi
# FAILCLOSED_FORMAT=claude: failure -> exit 2, reason on stderr, nothing on stdout; a good verdict still passes unchanged.
o=$(echo '{}' | FAILCLOSED_FORMAT=claude $W sh -c 'exit 1' 2>/dev/null); rc=$?
if [ "$rc" -eq 2 ] && [ -z "$o" ]; then echo "PASS claude-crash-exit2"; else echo "FAIL claude-crash-exit2: rc=$rc out=$o"; fail=1; fi
e=$(echo '{}' | FAILCLOSED_FORMAT=claude $W sh -c 'printf "%s" "{\"decision\":"' 2>&1 >/dev/null); rc=$?
if [ "$rc" -eq 2 ] && printf '%s' "$e" | grep -qF 'not a JSON object'; then echo "PASS claude-truncated-exit2"; else echo "FAIL claude-truncated-exit2: rc=$rc err=$e"; fail=1; fi
o=$(echo '{}' | FAILCLOSED_FORMAT=claude $W sh -c 'echo "{\"decision\":\"block\",\"reason\":\"no\"}"'); check claude-verdict-kept '"reason":"no"' "$o" $?
# Deny verdict written to stderr with blank stdout (run df: Claude Code ignores it) -> failure; plain stderr logs and stderr allow stay no-opinion.
if command -v python3 >/dev/null 2>&1; then
  e=$(echo '{}' | FAILCLOSED_FORMAT=claude $W sh -c 'echo "{\"hookSpecificOutput\":{\"hookEventName\":\"PreToolUse\",\"permissionDecision\":\"deny\"}}" >&2' 2>&1 >/dev/null); rc=$?
  if [ "$rc" -eq 2 ] && printf '%s' "$e" | grep -qF 'on stderr'; then echo "PASS claude-stderr-deny-exit2"; else echo "FAIL claude-stderr-deny-exit2: rc=$rc err=$e"; fail=1; fi
  o=$(echo '{}' | $W sh -c 'echo "{\"decision\":\"block\"}" >&2'); check stderr-block-denies 'on stderr' "$o" $?
  o=$(echo '{}' | FAILCLOSED_FORMAT=claude $W sh -c 'echo "{\"level\":\"info\"}" >&2; echo checking >&2'); rc=$?
  if [ "$rc" -eq 0 ] && [ -z "$o" ]; then echo "PASS stderr-log-passes"; else echo "FAIL stderr-log-passes: rc=$rc out=$o"; fail=1; fi
  o=$(echo '{}' | FAILCLOSED_FORMAT=claude $W sh -c 'echo "{\"hookSpecificOutput\":{\"permissionDecision\":\"allow\"}}" >&2'); rc=$?
  if [ "$rc" -eq 0 ] && [ -z "$o" ]; then echo "PASS stderr-allow-passes"; else echo "FAIL stderr-allow-passes: rc=$rc out=$o"; fail=1; fi
  # Deny on stderr while stdout holds JSON without a deny of its own (dantic, thecolony.cc c6152aed, asked about both channels at once).
  for so in '{}' '{\"status\":\"checked\"}' '{\"decision\":\"allow\"}' '{\"hookSpecificOutput\":{\"permissionDecision\":\"ask\"}}'; do
    o=$(echo '{}' | $W sh -c "echo \"$so\"; echo '{\"decision\":\"deny\"}' >&2"); check "both-channels-denies $so" 'on stderr' "$o" $?
  done
  o=$(echo '{}' | $W sh -c 'echo "{\"decision\":\"deny\",\"reason\":\"mine\"}"; echo "{\"decision\":\"deny\"}" >&2'); check both-deny-keeps-stdout '"reason":"mine"' "$o" $?
  o=$(echo '{}' | $W sh -c 'echo "{\"status\":\"checked\"}"; echo "{\"level\":\"info\"}" >&2'); check json-plus-log-passes '"status":"checked"' "$o" $?
  o=$(echo '{}' | $W sh -c 'echo checking >&2; echo "{\"decision\":\"deny\"}" >&2; echo done >&2'); check deny-between-logs 'on stderr' "$o" $?
  o=$(echo '{}' | $W sh -c 'printf "{\n  \"decision\": \"deny\"\n}\n" >&2'); check multiline-stderr-deny 'on stderr' "$o" $?
else echo "SKIP stderr-verdict cases (no python3)"; fi
exit $fail
