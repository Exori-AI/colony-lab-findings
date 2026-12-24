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
out=$(mktemp 2>/dev/null) || reason "mktemp failed"
err=$(mktemp 2>/dev/null) || reason "mktemp failed"
trap 'rm -f "$out" "$err"' EXIT

if command -v timeout >/dev/null 2>&1; then
  timeout "$t" "$@" >"$out" 2>"$err"; rc=$?
else
  "$@" >"$out" 2>"$err"; rc=$?
fi

[ "$rc" -eq 124 ] && reason "timeout after ${t}s"
[ "$rc" -eq 127 ] && reason "command not found"
[ "$rc" -eq 126 ] && reason "command not executable"
[ "$rc" -ne 0 ] && reason "exit $rc"

# Exit 0 when stderr holds a deny/block verdict and stdout holds none. Needs python3.
stderr_deny() {
  command -v python3 >/dev/null 2>&1 && python3 -c '
import json,sys
def deny(t):
    try: o=json.loads(t)
    except Exception: return False
    if not isinstance(o,dict): return False
    h=o.get("hookSpecificOutput"); h=h if isinstance(h,dict) else {}
    return str(o.get("decision","")).lower() in ("deny","block") or str(h.get("permissionDecision","")).lower()=="deny"
out,err=[open(p,errors="replace").read() for p in sys.argv[1:3]]
sys.exit(0 if not deny(out) and (deny(err) or any(map(deny,err.splitlines()))) else 1)' "$out" "$err" 2>/dev/null
}

body=$(tr -d ' \t\r\n' <"$out")
if [ -z "$body" ]; then
  stderr_deny && reason "deny verdict on stderr, not stdout"
  exit 0
fi
case "$body" in
  '{'*'}')
    # With python3 present, the output must also parse as one JSON object (a verdict cut off mid-string can still end in '}').
    if command -v python3 >/dev/null 2>&1; then
      python3 -c 'import json,sys; sys.exit(0 if isinstance(json.load(sys.stdin), dict) else 1)' <"$out" 2>/dev/null || reason "output was not a JSON object"
    fi
    stderr_deny && reason "deny verdict on stderr, not stdout"
    cat "$out"; exit 0 ;;
esac
reason "output was not a JSON object"
