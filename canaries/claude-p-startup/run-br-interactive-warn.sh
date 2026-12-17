#!/bin/sh
# Run br: does the interactive UI (not -p) show a dropped or partly skipped user settings file? See PREDICTION-br-interactive-warn.txt.
# No model needed: no prompt is typed. Harmless: the session idles 12 s at the input box and is killed. Throwaway HOME per cell.
set -u
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
pat='did not load|were skipped|settings error|settings warning|invalid settings|expected boolean|expected array|/doctor|settings\.json'
cell() {  # $1 label, $2 settings.json body
  h=$(mktemp -d "$W/brh.XXXX"); d=$(mktemp -d "$W/brr.XXXX"); mkdir -p "$h/.claude"
  printf '%s\n' "$2" > "$h/.claude/settings.json"
  printf '{"hasCompletedOnboarding":true,"theme":"dark","customApiKeyResponses":{"approved":["fake-not-a-key"],"rejected":[]},"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$d" > "$h/.claude/.claude.json"
  cp "$h/.claude/.claude.json" "$h/.claude.json"
  (cd "$d" && env -u CLAUDE_CODE_CHILD_SESSION -u CLAUDECODE HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude" DISABLE_AUTOUPDATER=1 \
    ANTHROPIC_BASE_URL=http://127.0.0.1:1 ANTHROPIC_API_KEY=fake-not-a-key TERM=xterm COLUMNS=120 LINES=40 \
    timeout 12 script -qfc "$C" "$h/screen.txt") >/dev/null 2>&1 </dev/null
  txt=$(python3 -c "
import re,sys;t=open(sys.argv[1],errors='replace').read();t=re.sub(r'\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07]*\x07|\x1b[()][0-9A-B]','',t);print(re.sub(r'\s+',' ',t))" "$h/screen.txt")
  up=no; printf '%s' "$txt" | grep -q 'Try "' && up=yes
  m=$(printf '%s' "$txt" | grep -o -i -E ".{0,60}($pat).{0,80}" | head -1)
  case "$1" in C0) [ -z "$m" ] && [ "$up" = yes ] || BAD=1;; esac
  echo "$1 | inputbox=$up | match: ${m:-none}"
  cd /; rm -rf "$h" "$d"
}
for c in ${CELLS:-C0 CD CS CR}; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    C0) cell C0 '{}';;
    CD) cell CD '{"disableAllHooks":"false"}';;
    CS) cell CS '{"permissions":{"deny":"Read(./.env)"}}';;
    CR) cell CR '{"permissions":{"deny":["Bash(ls) x"]}}';;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: control C0 showed a match or no input box" >&2; exit 3; }
