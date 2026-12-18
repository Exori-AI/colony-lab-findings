#!/bin/sh
# Run cm (12-18; prediction 5daad66, pushed alone first): does whitespace-only stdout count as "blank" for the Stop-hook
# missing-script rule? Same harness as runs ce/cl. Every cell but OK: stderr has node's ENOENT "no such file" line, exit 2.
# Cells: OK exit 0; B0 stdout "Checks failed"; W1 three spaces; W2 one tab; W3 "."; W4 three spaces without newline.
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
for c in OK B0 W1 W2 W3 W4; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' ;;
    B0) cell B0 "echo 'Checks failed'; echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2; exit 2" ;;
    W1) cell W1 "echo '   '; echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2; exit 2" ;;
    W2) cell W2 "printf '\\t\\n'; echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2; exit 2" ;;
    W3) cell W3 "echo '.'; echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2; exit 2" ;;
    W4) cell W4 "printf '   '; echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2; exit 2" ;;
  esac; i=$((i+1)); done; done
rexit
