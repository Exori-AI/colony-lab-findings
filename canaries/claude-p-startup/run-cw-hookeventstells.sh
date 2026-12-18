#!/bin/sh
# Run cw (12-18; prediction 7e17b2d, pushed alone first): do run cv's held/dropped tells (hook_response stdout, the
# "Stop hook feedback" record) survive a JSON block at exit 0 and a BOM-only stdout (cq's G2/G3)? Same harness as cv.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${CW_KEEP:-$(mktemp -d)}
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
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 --output-format stream-json --verbose --include-hook-events </dev/null >"$d/out.txt" 2>&1)
  s=0; [ -e "$cfg/STOPS" ] && s=$(wc -l < "$cfg/STOPS")
  fb=$(grep -c 'Stop hook feedback' "$d/out.txt")
  hr=$(python3 -c 'import json,sys
bad=0; first=None
for l in open(sys.argv[1]):
  l=l.strip()
  if not l: continue
  try: d=json.loads(l)
  except Exception: bad+=1; continue
  if first is None and d.get("subtype")=="hook_response" and d.get("hook_event")=="Stop": first=d
if first is None: print("ex=NA oc=NA sE=NA so=NA nonjson=%d" % bad)
else: print("ex=%s oc=%s sE=%d so=%s nonjson=%d" % (first.get("exit_code"), first.get("outcome"), first.get("stdout")=="", ascii(first.get("stdout"))[:40].replace(" ","_"), bad))' "$d/out.txt"); cp "$d/out.txt" "$W/$1-$3.out.jsonl"
  echo "$1 | STOPS=$s fb=$fb $hr | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
E="echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2"
J="echo '{\"decision\":\"block\",\"reason\":\"tests failed\"}'"
for c in OK B0 J0 DB; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' $i ;;
    B0) cell B0 "echo 'Checks failed'; $E; exit 2" $i ;;
    J0) cell J0 "$J; $E; exit 0" $i ;;
    DB) cell DB "printf '\\357\\273\\277\\n'; $E; exit 2" $i ;;
  esac; i=$((i+1)); done; done
rexit
