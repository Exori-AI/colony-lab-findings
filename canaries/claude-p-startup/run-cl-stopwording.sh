#!/bin/sh
# Run cl (12-18; prediction 85812ec, pushed alone first): edges of the Stop-hook missing-script rule. Hooks doc: for exit 2,
# "when stdout is blank and stderr contains No such file or can't open in any letter case, Claude Code assumes a missing
# script, so exit 2 is a non-blocking error." Same harness as run ce (hook blocks only on its first run; stub model; no login).
# Cells: OK/S0 controls as ce; C1-C8 = wordings and a one-empty-line stdout, listed in PREDICTION-cl-stopwording.txt.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 label, $2 body run on the hook's FIRST invocation only
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  cat > "$cfg/stop.sh" <<H
echo x >> "$cfg/STOPS"
[ -e "$cfg/BLOCKED1" ] && exit 0
touch "$cfg/BLOCKED1"
$2
H
  # $3 = hook script path override (S5/S6/S7: missing file), $4 = extra hook field (S6: onFailure), $5 = prefix (default "sh "; S7: none)
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"%s%s"%s}]}]}}' "${5-sh }" "${3:-$cfg/stop.sh}" "${4:-}" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  s=0; [ -e "$cfg/STOPS" ] && s=$(wc -l < "$cfg/STOPS")
  t=no; [ -e "$d/TOOLRAN" ] && t=yes
  echo "$1 | TOOLRAN=$t STOPS=$s | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
for c in OK S0 C1 C2 C3 C4 C5 C6 C7 C8; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' ;;
    S0) cell S0 'echo "FAILED test_a - assert 1 == 2" >&2; exit 2' ;;
    C1) cell C1 "echo \"Error: can't open fixture db\" >&2; exit 2" ;;
    C2) cell C2 'echo "FILENOTFOUND: NO SUCH FILE fixtures/a.json" >&2; exit 2' ;;
    C3) cell C3 "echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2; exit 2" ;;
    C4) cell C4 'echo "Error: cannot open fixtures/a.json" >&2; exit 2' ;;
    C5) cell C5 'echo "sh: 1: pytest: not found" >&2; exit 2' ;;
    C6) cell C6 'echo "The system cannot find the file specified." >&2; exit 2' ;;
    C7) cell C7 "echo ''; echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2; exit 2" ;;
    C8) cell C8 "echo \"Error: can’t open fixture db\" >&2; exit 2" ;;
  esac; i=$((i+1)); done; done
rexit
