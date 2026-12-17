#!/bin/sh
# Run bf: no-login probe of onFailure on TIMEOUT and INVALID JSON (run be covered exit 1 and missing command). A UserPromptSubmit hook fires before the model call, so a blocked
# prompt and a passed prompt can be told apart without auth: a passed prompt reaches the login check ("Not logged in").
# Cells (HOOK = the hook started; PASS = output says Not logged in, i.e. the prompt went on):
#   U0 hook exits 0 (control: PASS)          U2 hook exits 2 (control: blocked)
#   UT hook sleeps 5, timeout 1             UTB = UT + "onFailure":"block"   (TO = output says "timed out")
#   UJ hook prints "{not json", exits 0     UJB = UJ + "onFailure":"block"
# If U0 is not PASS or U2 is PASS, the login check does not sit after the hook on this version: VOID.
# Binary: $CLAUDE (default claude). Throwaway CLAUDE_CONFIG_DIR and HOME per cell. Harmless: hooks only touch a marker.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}
"$C" --version
cell() {  # $1 label, $2 command after the marker touch, $3 extra JSON fields
  h=$(mktemp -d "$W/bfh.XXXX"); d=$(mktemp -d "$W/bfr.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  printf '{"hooks":{"UserPromptSubmit":[{"hooks":[{"type":"command","command":"touch %s/HOOK; %s"%s}]}]}}' "$h" "$2" "$3" > "$CLAUDE_CONFIG_DIR/settings.json"
  (cd "$d" && timeout 60 "$C" -p ok --max-turns 1) </dev/null > "$h/out.txt" 2>&1; rc=$?
  hk=no; [ -e "$h/HOOK" ] && hk=yes; ps=no; grep -q 'Not logged in' "$h/out.txt" && ps=yes; to=no; grep -q "timed out" "$h/out.txt" && to=yes
  echo "$1 | HOOK $hk | PASS $ps | TO $to | rc $rc | out: $(tr '\n' ' ' < "$h/out.txt" | sed "s#$h#<h>#g; s#$d#<d>#g" | cut -c1-140) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
B=',"onFailure":"block"'; T=',"timeout":1'
for c in ${CELLS:-U0 U2 UT UTB UJ UJB}; do i=0; while [ $i -lt "$N" ]; do
  case $c in U0) cell U0 "exit 0" "";; U2) cell U2 "exit 2" "";; UT) cell UT "sleep 5" "$T";; UTB) cell UTB "sleep 5" "$T$B";;
    UJ) cell UJ "echo '{not json'" "";; UJB) cell UJB "echo '{not json'" "$B";; esac; i=$((i+1)); done; done
