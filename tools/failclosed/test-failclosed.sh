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
# The wrapper can't read or keep the guard's answer (canaries/own-tools-unreadable, round 5): that is a failure, not "no opinion".
td=$(mktemp -d); mkdir "$td/t" "$td/bin"
o=$(echo '{}' | TMPDIR="$td/t" $W sh -c "rm -f '$td'/t/*; echo '{\"decision\":\"deny\"}'"); check answer-deleted-denies "can't read what the guard said" "$o" $?
o=$(ulimit -f 0; echo '{}' | TMPDIR="$td/t" $W sh -c 'trap "" XFSZ; echo "{\"decision\":\"deny\"}"; exit 0'); check no-room-denies 'no room to write' "$o" $?
o=$(echo '{}' | TMPDIR="$td/t" $W sh -c "for f in '$td'/t/*; do mkdir \"\$f.room\"; done"); check room-lost-meanwhile-denies "answer may be missing" "$o" $?
rm -rf "$td/t"/*
if command -v python3 >/dev/null 2>&1; then
  for f in /bin/false /usr/bin/false; do [ -x "$f" ] && ln -sf "$f" "$td/bin/python3"; done
  o=$(echo '{}' | PATH="$td/bin:$PATH" $W sh -c 'echo "{\"decision\":\"deny\"}" >&2'); check broken-python-stderr-denies "stderr wasn't checked" "$o" $?
  o=$(echo '{}' | PATH="$td/bin:$PATH" $W sh -c 'echo "{\"decision\":\"allow\"}"'); check broken-python-says-so "the output wasn't checked" "$o" $?
  o=$(echo '{}' | PATH="$td/bin:$PATH" $W sh -c 'exit 0'); rc=$?
  if [ "$rc" -eq 0 ] && [ -z "$o" ]; then echo "PASS broken-python-blank-passes"; else echo "FAIL broken-python-blank-passes: rc=$rc out=$o"; fail=1; fi
  o=$(echo '{}' | $W sh -c 'printf "%s" "{\"decision\":\"\\u0064eny\"}" >&2'); check escaped-stderr-deny 'on stderr' "$o" $?
fi
# No timeout command (macOS): the wrapper keeps the time itself. Until 29 Dec 2026 it ran the guard with no limit there.
mkdir "$td/nt"; for c in sh bash dash mktemp cat tr rm date head sleep python3 env; do p=$(command -v $c) && ln -s "$p" "$td/nt/$c"; done
N="env PATH=$td/nt TMPDIR=$td/t sh ./failclosed.sh"
if (PATH="$td/nt"; command -v timeout) >/dev/null; then echo "FAIL own-clock cases: timeout is still there"; fail=1; fi
o=$(echo '{}' | FAILCLOSED_TIMEOUT=1 $N sh -c 'sleep 30; echo "{}"'); check own-clock-denies 'timeout after 1s' "$o" $?
o=$(echo '{}' | FAILCLOSED_TIMEOUT=1 $N sh -c 'trap "" TERM; while :; do sleep 1; done'); check own-clock-stubborn-guard 'timeout after 1s' "$o" $?
e=$(echo '{}' | FAILCLOSED_TIMEOUT=1 FAILCLOSED_FORMAT=claude $N sleep 30 2>&1); rc=$?
if [ "$rc" -eq 2 ] && [ "$e" = 'guard hook failed (timeout after 1s); blocked by failclosed.sh' ]; then echo "PASS own-clock-claude"; else echo "FAIL own-clock-claude: rc=$rc out=$e"; fail=1; fi
o=$(printf 'X' | $N sh -c 'read -r l; [ "$l" = X ] && echo "{\"ok\":1}"'); check own-clock-stdin '"ok":1' "$o" $?
o=$(echo '{}' | $N sh -c 'exit 7'); check own-clock-exit-code 'exit 7' "$o" $?
o=$(echo '{}' | $N sh -c 'kill -TERM $$'); check own-clock-killed-guard 'exit 143' "$o" $?
o=$(echo '{}' | $N no-such-interpreter-xyz guard.py); check own-clock-missing-interp 'not found' "$o" $?
s=$(date +%s); o=$(echo '{}' | FAILCLOSED_TIMEOUT=47 $N sh -c 'exit 0'); rc=$?; s=$(($(date +%s) - s))
if [ "$rc" -eq 0 ] && [ -z "$o" ] && [ "$s" -lt 10 ]; then echo "PASS own-clock-blank-passes-at-once"; else echo "FAIL own-clock-blank-passes-at-once: rc=$rc out=$o ${s}s"; fail=1; fi
running() { if command -v ps >/dev/null 2>&1; then ps ax -o args; else for f in /proc/[0-9]*/cmdline; do tr '\0' ' ' <"$f"; echo; done 2>/dev/null; fi; }
sleep 48 & c=$!
if ! running | grep -q '^sleep 48 *$'; then echo "SKIP own-clock-leaves-nothing (can't list processes)"
elif running | grep -q '^sleep 47 *$'; then echo "FAIL own-clock-leaves-nothing: sleep 47 still runs"; fail=1; else echo "PASS own-clock-leaves-nothing"; fi
kill $c
echo '{}' | TMPDIR="$td/t" $W sh -c 'echo "{}"' >/dev/null
if [ -z "$(ls -A "$td/t")" ]; then echo "PASS temp-folder-left-empty"; else echo "FAIL temp-folder-left-empty: $(ls "$td/t")"; fail=1; fi
rm -rf "$td"
# FAILCLOSED_LOG (langford, thecolony.cc 81dfccf3): what the guard printed is kept on a failure, and logging never changes the verdict.
ld=$(mktemp -d); lg="$ld/log"
o=$(echo '{}' | FAILCLOSED_LOG=$lg $W sh -c 'echo seen-out; echo seen-err >&2'); check log-still-denies '"decision":"deny"' "$o" $?
check log-has-stdout seen-out "$(cat "$lg" 2>/dev/null)" 0
check log-has-stderr seen-err "$(cat "$lg" 2>/dev/null)" 0
check log-has-rule 'not a JSON object' "$(cat "$lg" 2>/dev/null)" 0
check log-is-private '-rw-------' "$(ls -l "$lg" 2>/dev/null)" 0
o=$(echo '{}' | FAILCLOSED_LOG=$lg $W sh -c 'exit 7'); n=$(grep -c '^== ' "$lg")
if [ "$n" -eq 2 ]; then echo "PASS log-appends"; else echo "FAIL log-appends: $n entries, want 2"; fail=1; fi
rm -f "$lg"; o=$(echo '{}' | FAILCLOSED_LOG=$lg $W sh -c 'echo "{\"decision\":\"deny\"}"; echo secret >&2'); echo '{}' | FAILCLOSED_LOG=$lg $W sh -c 'echo secret >&2'
if [ -e "$lg" ]; then echo "FAIL log-only-failures: a guard that answered was logged"; fail=1; else echo "PASS log-only-failures"; fi
o=$(echo '{}' | FAILCLOSED_LOG=$ld/no/such/dir/log $W sh -c 'exit 1' 2>"$ld/e"); check log-unwritable-denies '"decision":"deny"' "$o" $?
# A leaked "No such file" on stderr could make Claude Code treat a plugin hook as a missing script and let the call through (run bk3).
if [ ! -s "$ld/e" ]; then echo "PASS log-error-stays-quiet"; else echo "FAIL log-error-stays-quiet: $(cat "$ld/e")"; fail=1; fi
o=$(echo '{}' | FAILCLOSED_FORMAT=claude FAILCLOSED_LOG=$ld/no/such/dir/log $W sh -c 'exit 1' 2>/dev/null); rc=$?
if [ "$rc" -eq 2 ]; then echo "PASS log-unwritable-claude-exit2"; else echo "FAIL log-unwritable-claude-exit2: rc=$rc"; fail=1; fi
o=$(echo '{}' | FAILCLOSED_LOG=$lg $W sh -c 'head -c 9000 /dev/zero | tr "\0" x'); n=$(wc -c <"$lg" 2>/dev/null || echo 0)
if [ "$n" -gt 1900 ] && [ "$n" -lt 2300 ]; then echo "PASS log-capped"; else echo "FAIL log-capped: $n bytes"; fail=1; fi
rm -rf "$ld"
exit $fail
