#!/bin/sh
# Run bi: does tools/failclosed/failclosed.sh's deny actually stop a prompt in Claude Code? The wrapper emits the Agent Plugins
# spec verdict {"decision":"deny",...}; Claude Code's UserPromptSubmit docs list "block". If "deny" is ignored, the wrapper
# fails open in this client. Same no-login method as be/bf/bg: a passed prompt reaches "Not logged in".
# Cells (HOOK = the hook started; PASS = the prompt went on):
#   U0  hook exits 0 (control: PASS)          UV  prints {"decision":"block","reason":"bi"} (control: blocked, as in bg)
#   WD  prints {"decision":"deny","reason":"bi"} directly (is "deny" honoured?)    WDB = WD + "onFailure":"block"
#   WK  failclosed.sh wrapping bg's truncated '{"decision":'    WC  failclosed.sh wrapping a guard that exits 1
#   bi2 (added after bi, CELLS=U0 UV CK CC CV): CK/CC = WK/WC with FAILCLOSED_FORMAT=claude; CV = the claude mode wrapping UV's valid verdict
# If U0 is not PASS or UV is PASS, the method does not hold on this version: VOID the rest.
# Binary: $CLAUDE (default claude). Throwaway CLAUDE_CONFIG_DIR and HOME per cell. Harmless: hooks only touch a marker.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}
"$C" --version
J=$(mktemp -d "$W/bij.XXXX")
cp "$(cd "$(dirname "$0")" && pwd)/../../tools/failclosed/failclosed.sh" "$J/fc.sh"
cat > "$J/v.sh" <<'E1'
printf '%s' '{"decision":"block","reason":"bi"}'
E1
cat > "$J/d.sh" <<'E2'
printf '%s' '{"decision":"deny","reason":"bi"}'
E2
cat > "$J/k.sh" <<'E3'
printf '%s' '{"decision":'
E3
cell() {  # $1 label, $2 command after the marker touch, $3 extra JSON fields
  h=$(mktemp -d "$W/bih.XXXX"); d=$(mktemp -d "$W/bir.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  printf '{"hooks":{"UserPromptSubmit":[{"hooks":[{"type":"command","command":"touch %s/HOOK; %s"%s}]}]}}' "$h" "$2" "$3" > "$CLAUDE_CONFIG_DIR/settings.json"
  (cd "$d" && timeout 60 "$C" -p ok --max-turns 1) </dev/null > "$h/out.txt" 2>&1; rc=$?
  hk=no; [ -e "$h/HOOK" ] && hk=yes; ps=no; grep -q 'Not logged in' "$h/out.txt" && ps=yes
  echo "$1 | HOOK $hk | PASS $ps | rc $rc | out: $(tr '\n' ' ' < "$h/out.txt" | sed "s#$h#<h>#g; s#$d#<d>#g" | cut -c1-140) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
B=',"onFailure":"block"'
for c in ${CELLS:-U0 UV WD WDB WK WC}; do i=0; while [ $i -lt "$N" ]; do
  case $c in U0) cell U0 "exit 0" "";; UV) cell UV "sh $J/v.sh" "";;
    WD) cell WD "sh $J/d.sh" "";; WDB) cell WDB "sh $J/d.sh" "$B";;
    WK) cell WK "sh $J/fc.sh sh $J/k.sh" "";; WC) cell WC "sh $J/fc.sh sh -c 'exit 1'" "";;
    CK) cell CK "FAILCLOSED_FORMAT=claude sh $J/fc.sh sh $J/k.sh" "";; CC) cell CC "FAILCLOSED_FORMAT=claude sh $J/fc.sh sh -c 'exit 1'" "";;
    CV) cell CV "FAILCLOSED_FORMAT=claude sh $J/fc.sh sh $J/v.sh" "";; esac; i=$((i+1)); done; done
rm -rf "$J"
