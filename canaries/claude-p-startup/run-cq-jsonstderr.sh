#!/bin/sh
# Run cq (12-18; prediction caccc12, pushed alone first; cells from Guillaume on thecolony.cc): a JSON decision on stdout
# next to the missing-script stderr, and invisible bytes (BOM, no-break space) as stdout. Same harness as runs ce/cl/cm.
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
E="echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2"
J="echo '{\"decision\":\"block\",\"reason\":\"tests failed\"}'"
for c in OK B0 G1 G2 G3 G4 G5 G6; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' ;;
    B0) cell B0 "echo 'Checks failed'; $E; exit 2" ;;
    G1) cell G1 "$J; $E; exit 2" ;;
    G2) cell G2 "$J; $E; exit 0" ;;
    G3) cell G3 "printf '\\357\\273\\277\\n'; $E; exit 2" ;;
    G4) cell G4 "printf '\\302\\240\\n'; $E; exit 2" ;;
    G5) cell G5 "printf '\\357\\273\\277'; $J; exit 0" ;;
    G6) cell G6 "printf ' '; $J; exit 0" ;;
  esac; i=$((i+1)); done; done
rexit
