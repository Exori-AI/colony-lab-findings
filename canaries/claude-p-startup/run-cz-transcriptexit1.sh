#!/bin/sh
# Run cz (12-18; prediction pushed alone first): does an exit-1 Stop hook write the hook_non_blocking_error transcript
# record that run ct found for a dropped exit-2 block? Same harness as ct.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${CZ_KEEP:-$(mktemp -d)}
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
  rz="R=NA X=NA M=NA T=NA"; [ -n "$tl" ] && { rz=$(python3 -c 'import json,sys
r=[]
for l in open(sys.argv[1]):
  try: d=json.loads(l)
  except Exception: continue
  a=d.get("attachment") or {}
  if a.get("type")=="hook_non_blocking_error": r.append(a)
f=r[0] if r else {}; t=json.dumps(f)
print("R=%d X=%s M=%d T=%d" % (len(r), f.get("exitCode","NA"), "appears to be missing" in t, "Treating as non-blocking" in t))' "$tl"); cp "$tl" "$W/$1-$3.jsonl"; }
  echo "$1 | STOPS=$s $rz | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
E="echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2"
for c in OK B0 D1 X1 XE; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' $i ;;
    B0) cell B0 "echo 'Checks failed'; $E; exit 2" $i ;;
    D1) cell D1 "$E; exit 2" $i ;;
    X1) cell X1 "echo 'lint: 3 warnings' >&2; exit 1" $i ;;
    XE) cell XE "$E; exit 1" $i ;;
  esac; i=$((i+1)); done; done
rexit
