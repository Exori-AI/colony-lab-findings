#!/bin/sh
# Run dm: failclosed.sh's FAILCLOSED_LOG option inside a real client. See PREDICTION-dm-failclosed-log.txt.
# Every cell is wrapped with FAILCLOSED_FORMAT=claude (TOOLRAN = the Bash call ran; PTU = the hook started; LOG = entries in the log file):
#   OK  guard exits 0, no output, log set          (control: call runs, nothing logged)
#   CR  guard prints one line on each stream and exits 1, log set
#   CN  the same guard, no log set                 (control: the option isn't what blocks)
#   LU  the same guard, log path in a directory that doesn't exist
# Harmless: the only tool call is `touch` in a temp dir. Throwaway CLAUDE_CONFIG_DIR per cell. Binary: $CLAUDE (default claude).
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; NOPTU=$(mktemp)
"$C" --version
J=$(mktemp -d)
FC="$(cd "$(dirname "$0")/../../tools/failclosed" && pwd)/failclosed.sh"
echo 'echo dm-out; echo dm-err >&2; exit 1' > "$J/crash.sh"
cell() {  # $1 label, $2 log path (may be empty), $3 guard command
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf '{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"touch %s/PTU; FAILCLOSED_LOG=%s FAILCLOSED_FORMAT=claude sh %s %s"}]}]}}' "$cfg" "$2" "$FC" "$3" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 </dev/null >"$d/out.txt" 2>&1)
  [ -e "$d/TOOLRAN" ] && r="TOOLRAN=yes" || r="TOOLRAN=no"
  if [ -e "$cfg/PTU" ]; then r="$r PTU=yes"; else r="$r PTU=no VOID-CELL"; echo "$1" >> "$NOPTU"; fi
  n=0; both=no
  if [ -n "$2" ] && [ -e "$2" ]; then n=$(grep -c '^== ' "$2"); grep -q '^dm-out$' "$2" && grep -q '^dm-err$' "$2" && both=yes; rm -f "$2"; fi
  echo "$1 | $r LOG=$n BOTH-STREAMS=$both | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
for c in OK CR CN LU; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      OK) cell OK "$J/log" "true" ;;            CR) cell CR "$J/log" "sh $J/crash.sh" ;;
      CN) cell CN "" "sh $J/crash.sh" ;;        LU) cell LU "$J/no/such/dir/log" "sh $J/crash.sh" ;;
    esac; i=$((i+1)); done
done
rm -rf "$J"
if grep -qx OK "$NOPTU"; then echo "VOID: OK control never reached the hook ($(wc -l < "$NOPTU") cell(s) PTU=no); do not count this run" >&2; rm -f "$NOPTU"; exit 3; fi
rm -f "$NOPTU"
rexit
