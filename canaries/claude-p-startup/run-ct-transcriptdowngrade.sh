#!/bin/sh
# Run ct (12-18; prediction b0a4ec3, pushed alone first): does the session transcript JSONL record that a Stop hook's
# exit 2 with blank stdout was downgraded to a stop? Follow-up to run cs (91d19d3). Same harness as cs, no --debug.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${CT_KEEP:-$(mktemp -d)}
"$C" --version; echo "transcripts kept in: <W>"
cell() {  # $1 label, $2 body run on the hook's FIRST invocation only, $3 rep
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  cat > "$cfg/stop.sh" <<H
echo x >> "$cfg/STOPS"
[ -e "$cfg/BLOCKED1" ] && exit 0
touch "$cfg/BLOCKED1"
$2
H
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"sh %s"}]}]}}' "$cfg/stop.sh" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  s=0; [ -e "$cfg/STOPS" ] && s=$(wc -l < "$cfg/STOPS")
  tl=$(find "$cfg/projects" -name '*.jsonl' 2>/dev/null | head -1)
  tJ=NA; tS=NA; [ -n "$tl" ] && { tJ=$(grep -c 'fixtures/a.json' "$tl"); tS=$(grep -c 'Checks failed' "$tl"); cp "$tl" "$W/$1-$3.jsonl"; }
  echo "$1 | STOPS=$s tJ=$tJ tS=$tS | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-60) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
E="echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2"
for c in OK B0 D1; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' $i ;;
    B0) cell B0 "echo 'Checks failed'; $E; exit 2" $i ;;
    D1) cell D1 "$E; exit 2" $i ;;
  esac; i=$((i+1)); done; done
rexit
