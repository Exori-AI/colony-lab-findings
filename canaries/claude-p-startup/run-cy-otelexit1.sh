#!/bin/sh
# Run cy (12-18; prediction pushed alone first): does an exit-1 Stop hook log the same OTel num_* values as cx's
# dropped block? Same harness as cx; also dumps the first Stop hook_execution_complete attributes for a key/value diff.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${CY_KEEP:-$(mktemp -d)}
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
  (export CLAUDE_CONFIG_DIR="$cfg" CLAUDE_CODE_ENABLE_TELEMETRY=1 OTEL_LOGS_EXPORTER=console OTEL_METRICS_EXPORTER=none OTEL_TRACES_EXPORTER=none OTEL_LOGS_EXPORT_INTERVAL=500; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  s=0; [ -e "$cfg/STOPS" ] && s=$(wc -l < "$cfg/STOPS")
  hr=$(python3 -c 'import re,sys
t=open(sys.argv[1]).read()
blocks=t.split("body: \"claude_code.hook_execution_complete\"")[1:]
n=len(blocks)
for b in blocks:
  a=b[:b.find("\n  },")]
  if "Stop" not in a: continue
  g=lambda k: (re.search(r"\b"+k+r"\"?: \"?([^\",\n]*)", a) or [None,"NA"])[1]
  print("nb=%s nn=%s ns=%s nc=%s hc=%d" % (g("num_blocking"), g("num_non_blocking_error"), g("num_success"), g("num_cancelled"), n)); break
else: print("nb=NA nn=NA ns=NA nc=NA hc=%d" % n)' "$d/out.txt"); cp "$d/out.txt" "$W/$1-$3.out.txt"
  echo "$1 | STOPS=$s $hr | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
E="echo \"Error: ENOENT: no such file or directory, open 'fixtures/a.json'\" >&2"
J="echo '{\"decision\":\"block\",\"reason\":\"tests failed\"}'"
for c in OK B0 DE X1 XE; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' $i ;;
    B0) cell B0 "echo 'Checks failed'; $E; exit 2" $i ;;
    DE) cell DE "$E; exit 2" $i ;;
    X1) cell X1 "echo 'lint: 3 warnings' >&2; exit 1" $i ;;
    XE) cell XE "$E; exit 1" $i ;;
  esac; i=$((i+1)); done; done
rexit
