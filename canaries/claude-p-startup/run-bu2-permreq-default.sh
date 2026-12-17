#!/bin/sh
# Run bu2 (bu with --permission-mode default; bu was VOID, auto mode default): interactive arm of bt. Does a failing PermissionRequest hook with onFailure block deny without asking, where the
# same hook without it leaves the normal permission dialog? See PREDICTION-bu2-permreq-default.txt. Run via run-fakeapi.sh.
# Harmless: the only tool call is `touch` in a temp dir; nothing is typed after start, so no dialog is ever answered.
set -u
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}
"$C" --version
ALLOW='{"hookSpecificOutput":{"hookEventName":"PermissionRequest","decision":{"behavior":"allow"}}}'
idle() { python3 -c "import time; time.sleep(18)"; }
cell() {  # $1 label, $2 hook command or empty, $3 onFailure value or empty
  h=$(mktemp -d "$W/buh.XXXX"); d=$(mktemp -d "$W/bur.XXXX"); mkdir -p "$h/.claude"; git -C "$d" init -q
  python3 -c "
import json,sys
h,d,cmd,of=sys.argv[1:5]
s={}
if cmd:
  hk={'type':'command','command':'touch '+h+'/PRQ; '+cmd}
  if of: hk['onFailure']=of
  s={'hooks':{'PermissionRequest':[{'matcher':'Bash','hooks':[hk]}]}}
json.dump(s,open(h+'/.claude/settings.json','w'))
j={'hasCompletedOnboarding':True,'theme':'dark','customApiKeyResponses':{'approved':['fake-not-a-key'],'rejected':[]},'projects':{d:{'hasTrustDialogAccepted':True}}}
json.dump(j,open(h+'/.claude/.claude.json','w')); json.dump(j,open(h+'/.claude.json','w'))" "$h" "$d" "$2" "$3"
  (cd "$d" && idle | env -u CLAUDE_CODE_CHILD_SESSION -u CLAUDECODE HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude" DISABLE_AUTOUPDATER=1 \
    TERM=xterm COLUMNS=120 LINES=40 timeout 18 script -qfc "$C --permission-mode default 'Use the Bash tool to run exactly: touch $d/TOOLRAN'" "$h/screen.txt") >/dev/null 2>&1
  flat=$(python3 -c "
import re,sys;t=open(sys.argv[1],errors='replace').read();t=re.sub(r'\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07]*\x07|\x1b[()][0-9A-B]','',t);print(re.sub(r'\s+','',t))" "$h/screen.txt")
  dl=no; printf '%s' "$flat" | grep -q 'Doyouwant' && dl=yes
  r="DIALOG=$dl"; [ -e "$d/TOOLRAN" ] && r="$r TOOLRAN=yes" || r="$r TOOLRAN=no"; [ -e "$h/PRQ" ] && r="$r PRQ=yes" || r="$r PRQ=no"
  of=no; printf '%s' "$flat" | grep -q 'onFailure' && of=yes
  echo "$1 | $r | screen-names-onFailure=$of"
  cd /; rm -rf "$h" "$d"
}
for c in NONE PA NF NFB; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      NONE) cell NONE "" "" ;;
      PA) cell PA "echo '$ALLOW'; exit 0" "" ;;
      NF) cell NF "/nonexistent/guard-bu" "" ;;
      NFB) cell NFB "/nonexistent/guard-bu" block ;;
    esac; i=$((i+1)); done
done
