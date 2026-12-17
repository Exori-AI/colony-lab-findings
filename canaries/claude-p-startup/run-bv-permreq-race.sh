#!/bin/sh
# Run bv: race between a person's answer in the permission dialog and a slow PermissionRequest hook (interactive,
# --permission-mode default). See PREDICTION-bv-permreq-race.txt. Run via run-fakeapi.sh. Harmless: `touch` in a temp dir.
# The "person" is a key written to the PTY at 8 s: Enter (the cursor is on "1. Yes") or Esc (cancel).
set -u
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}
"$C" --version
DENY='{"hookSpecificOutput":{"hookEventName":"PermissionRequest","decision":{"behavior":"deny","message":"bv guard says no"}}}'
ALLOW='{"hookSpecificOutput":{"hookEventName":"PermissionRequest","decision":{"behavior":"allow"}}}'
cell() {  # $1 label, $2 hook command or empty, $3 key: enter|esc|none
  h=$(mktemp -d "$W/bvh.XXXX"); d=$(mktemp -d "$W/bvr.XXXX"); mkdir -p "$h/.claude"; git -C "$d" init -q
  python3 -c "
import json,sys
h,d,cmd=sys.argv[1:4]
s={}
if cmd: s={'hooks':{'PermissionRequest':[{'matcher':'Bash','hooks':[{'type':'command','command':'touch '+h+'/PRQ; '+cmd.replace('@END','touch '+h+'/PRQEND')}]}]}}
json.dump(s,open(h+'/.claude/settings.json','w'))
j={'hasCompletedOnboarding':True,'theme':'dark','customApiKeyResponses':{'approved':['fake-not-a-key'],'rejected':[]},'projects':{d:{'hasTrustDialogAccepted':True}}}
json.dump(j,open(h+'/.claude/.claude.json','w')); json.dump(j,open(h+'/.claude.json','w'))" "$h" "$d" "$2"
  (cd "$d" && python3 -c "
import sys,time
k={'enter':'\r','esc':'\x1b','none':''}[sys.argv[1]]
time.sleep(8); sys.stdout.write(k); sys.stdout.flush(); time.sleep(12)" "$3" | env -u CLAUDE_CODE_CHILD_SESSION -u CLAUDECODE HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude" \
    DISABLE_AUTOUPDATER=1 TERM=xterm COLUMNS=120 LINES=40 timeout 20 script -qfc "$C --permission-mode default 'Use the Bash tool to run exactly: touch $d/TOOLRAN'" "$h/screen.txt") >/dev/null 2>&1
  r=""; for f in TOOLRAN; do [ -e "$d/$f" ] && r="$r $f=yes" || r="$r $f=no"; done
  for f in PRQ PRQEND; do [ -e "$h/$f" ] && r="$r $f=yes" || r="$r $f=no"; done
  flat=$(python3 -c "
import re,sys;t=open(sys.argv[1],errors='replace').read();t=re.sub(r'\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07]*\x07|\x1b[()][0-9A-B]','',t);print(re.sub(r'\s+','',t))" "$h/screen.txt")
  g=no; printf '%s' "$flat" | grep -q 'bvguardsaysno' && g=yes
  echo "$1 |$r | screen-shows-guard-message=$g"
  cd /; rm -rf "$h" "$d"
}
for c in K SD SDK FDK SAE; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      K)   cell K "" enter ;;
      SD)  cell SD "sleep 14; @END; echo '$DENY'" none ;;
      SDK) cell SDK "sleep 14; @END; echo '$DENY'" enter ;;
      FDK) cell FDK "@END; echo '$DENY'" enter ;;
      SAE) cell SAE "sleep 14; @END; echo '$ALLOW'" esc ;;
    esac; i=$((i+1)); done
done
