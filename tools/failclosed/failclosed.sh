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
#      FAILCLOSED_LOG=<file>: on a failure, append the rule that fired and the first 2000 bytes of the guard's stdout and stderr.
#                             Off by default: a guard's output can quote the command it judged, secrets included. New files are mode 600.
#
# Rules:
#   guard exits 0, stdout blank            -> pass through (no opinion), unless stderr holds a deny/block verdict (below)
#   guard exits 0, stdout is one JSON object -> pass through unchanged, unless it holds no deny and stderr does (below)
#   anything else (nonzero, timeout, not found, other stdout) -> deny JSON, exit 0
# Default is spec format. Claude Code's own hooks use exit 2 or hookSpecificOutput; set FAILCLOSED_FORMAT=claude there.
# A deny on the wrong stream: Claude Code reads the JSON verdict from stdout only, so a guard that prints its deny JSON
# to stderr and exits 0 lets the call run (run df, 18 Dec 2026). If stdout has no deny of its own (blank, {}, a status object,
# even an allow) and stderr, whole or any one line, parses as a JSON object whose decision/permissionDecision is deny or block,
# that is a failure here too. Until 24 Dec 2026 only blank stdout was checked. Needs python3; other stderr is ignored.
# Limits: without python3 the '{...}' test is a shape check only; with python3 the output must parse. stdin is passed to the guard once.

# A log that can't be written must not change the verdict, so every error in here is dropped.
keep() {
  [ -n "${FAILCLOSED_LOG:-}" ] || return 0
  ( umask 077
    { printf '== %s %s\n-- stdout\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$1"; head -c 2000 "${out:-/dev/null}"
      printf '\n-- stderr\n'; head -c 2000 "${err:-/dev/null}"; echo; } >>"$FAILCLOSED_LOG" ) 2>/dev/null || :
}

reason() {
  keep "$1"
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
# With a template, because macOS's mktemp doesn't look at TMPDIR without one.
out=$(mktemp "${TMPDIR:-/tmp}/failclosed.XXXXXX" 2>/dev/null) || reason "mktemp failed"
err=$(mktemp "${TMPDIR:-/tmp}/failclosed.XXXXXX" 2>/dev/null) || reason "mktemp failed"
tidy() { trap 'rm -f "$out" "$err" "$out.room" 2>/dev/null' EXIT; }
# On a full disk the guard's deny never reaches $out, and a blank $out reads as "no opinion". So try a write after it.
# In a subshell, because a file size limit kills the shell that writes.
room() { { (printf x >"$out.room") && [ -s "$out.room" ] && rm -f "$out.room"; } 2>/dev/null; }

if command -v timeout >/dev/null 2>&1; then
  tidy
  timeout "$t" "$@" >"$out" 2>"$err"; rc=$?
else
  # macOS has no timeout command. The guard runs in the background with our stdin, and a second process stops it when time
  # is up (TERM, one second later KILL) and exits 124. That one writes nowhere, or the client could wait for it.
  exec 3<&0
  "$@" <&3 3<&- >"$out" 2>"$err" & guard=$!
  (
    trap 'kill -9 $! 2>/dev/null; exit 0' TERM   # -9, because a sleep that is just starting can lose a TERM
    sleep "$t" & wait $!
    trap 'kill -9 $! 2>/dev/null; exit 124' TERM
    kill "$guard" 2>/dev/null || exit 0
    sleep 1 & wait $!
    kill -9 "$guard" 2>/dev/null; exit 124
  ) <&- 3<&- >/dev/null 2>&1 & clock=$!
  tidy   # only now: a clock stopped in its first moment still has our EXIT trap, and would delete the answer
  exec 3<&-
  { wait "$guard"; rc=$?; kill "$clock"; wait "$clock"; [ $? -eq 124 ] && rc=124; } 2>/dev/null
fi

[ "$rc" -eq 124 ] && reason "timeout after ${t}s"
[ "$rc" -eq 127 ] && reason "command not found"
[ "$rc" -eq 126 ] && reason "command not executable"
[ "$rc" -ne 0 ] && reason "exit $rc"
{ [ -r "$out" ] && [ -r "$err" ]; } || reason "can't read what the guard said, its output file is gone or locked"
room || reason "no room to write in the temp folder, so the guard's answer may be missing"

# Denies when stderr holds a deny/block verdict and stdout holds none. Needs python3; one that doesn't run is a failure too.
check_stderr() {
  command -v python3 >/dev/null 2>&1 && [ -s "$err" ] || return 0
  python3 -c '
import json,sys
def deny(t):
    try: o=json.loads(t)
    except Exception: return False
    if not isinstance(o,dict): return False
    h=o.get("hookSpecificOutput"); h=h if isinstance(h,dict) else {}
    return str(o.get("decision","")).lower() in ("deny","block") or str(h.get("permissionDecision","")).lower()=="deny"
out,err=[open(p,errors="replace").read() for p in sys.argv[1:3]]
sys.exit(10 if not deny(out) and (deny(err) or any(map(deny,err.splitlines()))) else 0)' "$out" "$err" 2>/dev/null
  case $? in
    0) ;;
    10) reason "deny verdict on stderr, not stdout" ;;
    *) reason "python3 didn't run, so stderr wasn't checked for a deny" ;;
  esac
}

body=$(tr -d ' \t\r\n' <"$out")
if [ -z "$body" ]; then
  check_stderr
  exit 0
fi
case "$body" in
  '{'*'}')
    # With python3 present, the output must also parse as one JSON object (a verdict cut off mid-string can still end in '}').
    if command -v python3 >/dev/null 2>&1; then
      python3 -c '
import json,sys
try: ok=isinstance(json.load(sys.stdin),dict)
except Exception: ok=False
sys.exit(0 if ok else 10)' <"$out" 2>/dev/null
      case $? in
        0) ;;
        10) reason "output was not a JSON object" ;;
        *) reason "python3 didn't run, so the output wasn't checked" ;;
      esac
    fi
    check_stderr
    cat "$out"; exit 0 ;;
esac
reason "output was not a JSON object"
