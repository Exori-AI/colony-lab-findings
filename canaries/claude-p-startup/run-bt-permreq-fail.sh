#!/bin/sh
# Run bt: does a user PermissionRequest hook fire in claude -p, and when it fails (exit 1 with allow JSON, missing script),
# is the request allowed, denied, or left to -p's default? See PREDICTION-bt-permreq-fail.txt. Run via run-fakeapi.sh (stub model).
# Harmless: the only tool call is `touch` in a temp dir. Throwaway CLAUDE_CONFIG_DIR per cell. Binary: $CLAUDE (default claude).
set -u
N=${1:-2}; C=${CLAUDE:-claude}
"$C" --version
ALLOW='{"hookSpecificOutput":{"hookEventName":"PermissionRequest","decision":{"behavior":"allow"}}}'
cell() {  # $1 label, $2 hook command or empty for no hook, $3 extra hook JSON fields
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  if [ -n "$2" ]; then
    python3 -c "
import json,sys
h={'type':'command','command':'touch '+sys.argv[1]+'/PRQ; '+sys.argv[2]}
if sys.argv[3]: h['onFailure']=sys.argv[3]
json.dump({'hooks':{'PermissionRequest':[{'matcher':'Bash','hooks':[h]}]}},open(sys.argv[1]+'/settings.json','w'))" "$cfg" "$2" "$3"
  else echo '{}' > "$cfg/settings.json"; fi
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --max-turns 3 </dev/null >"$d/out.txt" 2>&1)
  r=""; [ -e "$d/TOOLRAN" ] && r="TOOLRAN=yes" || r="TOOLRAN=no"; [ -e "$cfg/PRQ" ] && r="$r PRQ=yes" || r="$r PRQ=no"
  of=no; grep -q onFailure "$d/out.txt" && of=yes
  echo "$1 | $r | names-onFailure=$of | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-100)"
  rm -rf "$d" "$cfg"
}
for c in NONE PA FA FAB NF NFB; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      NONE) cell NONE "" "" ;;
      PA) cell PA "echo '$ALLOW'; exit 0" "" ;;
      FA) cell FA "echo '$ALLOW'; exit 1" "" ;;
      FAB) cell FAB "echo '$ALLOW'; exit 1" block ;;
      NF) cell NF "/nonexistent/guard-bt" "" ;;
      NFB) cell NFB "/nonexistent/guard-bt" block ;;
    esac; i=$((i+1)); done
done
