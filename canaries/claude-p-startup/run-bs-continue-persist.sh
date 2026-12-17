#!/bin/sh
# Run bs: is "Continue without these settings" remembered across starts? See PREDICTION-bs-continue-persist.txt.
# No model needed: no prompt is typed. Harmless: two short idle starts per run, then killed. Throwaway HOME per run.
set -u
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}
"$C" --version
strip() { python3 -c "
import re,sys;t=open(sys.argv[1],errors='replace').read();t=re.sub(r'\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07]*\x07|\x1b[()][0-9A-B]','',t);print(re.sub(r'\s+',' ',t))" "$1"; }
keys3() {  # type "3" at 6 s, Enter at 7 s, keep stdin open to 14 s
  python3 -c "
import sys,time
time.sleep(6); sys.stdout.write('3'); sys.stdout.flush(); time.sleep(1); sys.stdout.write('\r'); sys.stdout.flush(); time.sleep(7)"; }
idle() { python3 -c "import time; time.sleep(12)"; }
start() {  # $1 seconds, $2 screen file, $3 feeder function
  (cd "$d" && $3 | env -u CLAUDE_CODE_CHILD_SESSION -u CLAUDECODE HOME="$h" \
    CLAUDE_CONFIG_DIR="$h/.claude" DISABLE_AUTOUPDATER=1 ANTHROPIC_BASE_URL=http://127.0.0.1:1 ANTHROPIC_API_KEY=fake-not-a-key \
    TERM=xterm COLUMNS=120 LINES=40 timeout "$1" script -qfc "$C" "$2") >/dev/null 2>&1
}
i=0; while [ $i -lt "$N" ]; do
  h=$(mktemp -d "$W/bsh.XXXX"); d=$(mktemp -d "$W/bsr.XXXX"); mkdir -p "$h/.claude"
  echo '{"permissions":{"deny":"Read(./.env)"}}' > "$h/.claude/settings.json"
  printf '{"hasCompletedOnboarding":true,"theme":"dark","customApiKeyResponses":{"approved":["fake-not-a-key"],"rejected":[]},"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$d" > "$h/.claude/.claude.json"
  cp "$h/.claude/.claude.json" "$h/.claude.json"
  start 14 "$h/s1.txt" keys3
  t1=$(strip "$h/s1.txt" | sed 's/.*Continuewithoutthesesettings//'); up1=no; printf '%s' "$t1" | grep -q 'Try "' && up1=yes
  start 12 "$h/s2.txt" idle
  t2=$(strip "$h/s2.txt"); e2=no; printf '%s' "$t2" | grep -q 'SettingsError' && e2=yes; up2=no; printf '%s' "$t2" | grep -q 'Try "' && up2=yes
  keys=$(python3 -c "
import json,sys
for f in sys.argv[1:]:
  try: print(f.split('/')[-1], sorted(json.load(open(f)).keys()))
  except Exception as e: print(f.split('/')[-1], 'unreadable', e)" "$h/.claude.json" "$h/.claude/.claude.json" | tr '\n' ' ')
  echo "run$i | S1 inputbox-after-3=$up1 | S2 SettingsError=$e2 inputbox=$up2 | json keys: $keys"
  cd /; rm -rf "$h" "$d"; i=$((i+1))
done
