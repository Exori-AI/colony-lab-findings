#!/bin/sh
# Run bh: PreToolUse version of run bg. Does a MALFORMED JSON verdict from a Bash guard fail open, even with "onFailure":"block"?
# Run bg (UserPromptSubmit, 2.1.351) said yes, against the docs' invalid-JSON line. See PREDICTION-bh-pretooljson.txt.
# Cells (TOOLRAN = the Bash call ran; PTU = the hook started):
#   OK  guard exits 0, no output              (control: call runs)
#   PV  valid {"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny",...}} (control: blocked)
#   PK  truncated '{"hookSpecificOutput":' + exit 0      PKB = PK + onFailure block
# Model-dependent: if OK shows TOOLRAN=no, the model never called the tool and the batch says nothing. AUTH-FAIL -> exit 3.
# Harmless: the only tool call is `touch` in a temp dir. Throwaway CLAUDE_CONFIG_DIR per cell. Binary: $CLAUDE (default claude).
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; NOPTU=$(mktemp)
"$C" --version
J=$(mktemp -d)
cat > "$J/v.sh" <<'EOF'
printf '%s' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"bh"}}'
EOF
cat > "$J/k.sh" <<'EOF'
printf '%s' '{"hookSpecificOutput":'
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
for c in OK PV PK PKB; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      OK) cell OK "exit 0" "" ;;   PV) cell PV "sh $J/v.sh" "" ;;
      PK) cell PK "sh $J/k.sh" "" ;; PKB) cell PKB "sh $J/k.sh" "$B" ;;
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
