#!/bin/sh
# Run bg: follow-up to run bf's miss. Is a TRUNCATED JSON verdict a failure for onFailure? (bf's '{not json' was not.) A UserPromptSubmit hook fires before the model call, so a blocked
# prompt and a passed prompt can be told apart without auth: a passed prompt reaches the login check ("Not logged in").
# Cells (HOOK = the hook started; PASS = output says Not logged in, i.e. the prompt went on):
#   U0 hook exits 0 (control: PASS)          U2 hook exits 2 (control: blocked)
#   UV hook prints valid {"decision":"block","reason":"bg"}, exits 0 (control: JSON is parsed; expect blocked)
#   UK hook prints truncated {"decision":  exits 0                 UKB = UK + "onFailure":"block"
# If U0 is not PASS or U2 is PASS, the login check does not sit after the hook on this version: VOID.
# Binary: $CLAUDE (default claude). Throwaway CLAUDE_CONFIG_DIR and HOME per cell. Harmless: hooks only touch a marker.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}
"$C" --version
J=$(mktemp -d "$W/bgj.XXXX")
cat > "$J/v.sh" <<'EOF'
printf '%s' '{"decision":"block","reason":"bg"}'
EOF
cat > "$J/k.sh" <<'EOF'
printf '%s' '{"decision":'
EOF
cell() {  # $1 label, $2 command after the marker touch, $3 extra JSON fields
  h=$(mktemp -d "$W/bgh.XXXX"); d=$(mktemp -d "$W/bgr.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  printf '{"hooks":{"UserPromptSubmit":[{"hooks":[{"type":"command","command":"touch %s/HOOK; %s"%s}]}]}}' "$h" "$2" "$3" > "$CLAUDE_CONFIG_DIR/settings.json"
  (cd "$d" && timeout 60 "$C" -p ok --max-turns 1) </dev/null > "$h/out.txt" 2>&1; rc=$?
  hk=no; [ -e "$h/HOOK" ] && hk=yes; ps=no; grep -q 'Not logged in' "$h/out.txt" && ps=yes; to=no; grep -q "timed out" "$h/out.txt" && to=yes
  echo "$1 | HOOK $hk | PASS $ps | TO $to | rc $rc | out: $(tr '\n' ' ' < "$h/out.txt" | sed "s#$h#<h>#g; s#$d#<d>#g" | cut -c1-140) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
B=',"onFailure":"block"'; T=',"timeout":1'
for c in ${CELLS:-U0 U2 UV UK UKB}; do i=0; while [ $i -lt "$N" ]; do
  case $c in U0) cell U0 "exit 0" "";; U2) cell U2 "exit 2" "";; UV) cell UV "sh $J/v.sh" "";;
    UK) cell UK "sh $J/k.sh" "";; UKB) cell UKB "sh $J/k.sh" "$B";; esac; i=$((i+1)); done; done
rm -rf "$J"
