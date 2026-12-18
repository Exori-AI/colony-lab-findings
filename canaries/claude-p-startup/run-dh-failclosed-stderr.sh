#!/bin/sh
# Run dh: after the stderr-verdict check was added to tools/failclosed/failclosed.sh, does a guard that writes its deny
# only to stderr now block, while stderr logs and a stderr allow stay no-opinion? See PREDICTION-dh-failclosed-stderr.txt.
# Cells (TOOLRAN = the Bash call ran; PTU = the hook started):
#   OK  guard exits 0, no output              (control: call runs)
#   PV  valid {"hookSpecificOutput":{...,"permissionDecision":"deny",...}} (control: blocked)
#   WE  PV's JSON on stderr only, wrapped    WS  "checking command..." on stderr only, wrapped
#   WA  an allow verdict on stderr only, wrapped     (wrapped = FAILCLOSED_FORMAT=claude sh failclosed.sh)
# Model-dependent: if OK shows TOOLRAN=no, the model never called the tool and the batch says nothing. AUTH-FAIL -> exit 3.
# Harmless: the only tool call is `touch` in a temp dir. Throwaway CLAUDE_CONFIG_DIR per cell. Binary: $CLAUDE (default claude).
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; NOPTU=$(mktemp)
"$C" --version
J=$(mktemp -d)
FC="$(cd "$(dirname "$0")/../../tools/failclosed" && pwd)/failclosed.sh"
cat > "$J/v.sh" <<'EOF'
printf '%s' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"dh"}}'
EOF
cat > "$J/ws.sh" <<'EOF'
echo 'checking command...' >&2
EOF
cat > "$J/wa.sh" <<'EOF'
printf '%s' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"allow"}}' >&2
EOF
cat > "$J/er.sh" <<'EOF'
sh "$(dirname "$0")/v.sh" >&2
EOF
cell() {  # $1 label, $2 hook command, $3 extra hook JSON fields (may be empty)
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf '{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"touch %s/PTU; %s"%s}]}]}}' "$cfg" "$2" "$3" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 </dev/null >"$d/out.txt" 2>&1)
  r=""; [ -e "$d/TOOLRAN" ] && r="TOOLRAN=yes" || r="TOOLRAN=no"; [ -e "$cfg/PTU" ] && r="$r PTU=yes" || r="$r PTU=no VOID-CELL"; [ -e "$cfg/PTU" ] || echo "$1" >> "$NOPTU"
  echo "$1 | $r | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
B=',"onFailure":"block"'
for c in OK PV WE WS WA; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      OK) cell OK "exit 0" "" ;;   PV) cell PV "sh $J/v.sh" "" ;;
      WE) cell WE "FAILCLOSED_FORMAT=claude sh $FC sh $J/er.sh" "" ;;
      WS) cell WS "FAILCLOSED_FORMAT=claude sh $FC sh $J/ws.sh" "" ;;
      WA) cell WA "FAILCLOSED_FORMAT=claude sh $FC sh $J/wa.sh" "" ;;
    esac; i=$((i+1)); done
done
rm -rf "$J"
# Control gate: if any OK cell never reached the hook, the batch says nothing (header). Exit 3, like AUTH-FAIL.
if grep -qx OK "$NOPTU"; then echo "VOID: OK control never reached the hook ($(wc -l < "$NOPTU") cell(s) PTU=no); do not count this run" >&2; rm -f "$NOPTU"; exit 3; fi
rm -f "$NOPTU"
rexit
# Validity (inherited from run bd): a cell counts only if PTU=yes, i.e. the model
# asked for the tool and the hook started. TOOLRAN=no with PTU=no is "never reached the tool", not a block: VOID that cell.
# Enforced in code: a PTU=no line carries VOID-CELL (08:5xZ).
