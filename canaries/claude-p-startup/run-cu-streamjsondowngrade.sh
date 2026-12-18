#!/bin/sh
# Run cu (12-18; prediction d328fee, pushed alone first): does -p --output-format stream-json --verbose carry a
# Stop hook's exit 2 that was downgraded to a stop? Follow-up to cs (91d19d3) and ct (7637990). Same harness as ct.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${CU_KEEP:-$(mktemp -d)}
"$C" --version; echo "outputs kept in: <W>"
cell() {  # $1 label, $2 body run on the hook's FIRST invocation only, $3 rep
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  cat > "$cfg/stop.sh" <<H
echo x >> "$cfg/STOPS"
[ -e "$cfg/BLOCKED1" ] && exit 0
touch "$cfg/BLOCKED1"
$2
H
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"sh %s"}]}]}}' "$cfg/stop.sh" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 --output-format stream-json --verbose </dev/null >"$d/out.txt" 2>&1)
  s=0; [ -e "$cfg/STOPS" ] && s=$(wc -l < "$cfg/STOPS")
  nB=$(grep -c -E 'non_blocking|Treating as non-blocking' "$d/out.txt"); sJ=$(grep -c 'fixtures/a.json' "$d/out.txt")
  bad=$(python3 -c 'import json,sys
n=0
for l in open(sys.argv[1]):
  l=l.strip()
  if not l: continue
  try: json.loads(l)
  except Exception: n+=1
print(n)' "$d/out.txt"); cp "$d/out.txt" "$W/$1-$3.out.jsonl"
  echo "$1 | STOPS=$s nB=$nB sJ=$sJ nonjson=$bad | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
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
