#!/bin/sh
# Run cx (12-18; prediction 24c7601, pushed alone first): does OpenTelemetry (console logs exporter) name a dropped
# Stop hook block? Reads the first Stop hook_execution_complete event's num_* attributes. Same harness as cw.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${CX_KEEP:-$(mktemp -d)}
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
for c in OK B0 DE DB J0; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' $i ;;
    B0) cell B0 "echo 'Checks failed'; $E; exit 2" $i ;;
    DE) cell DE "$E; exit 2" $i ;;
    J0) cell J0 "$J; $E; exit 0" $i ;;
    DB) cell DB "printf '\\357\\273\\277\\n'; $E; exit 2" $i ;;
  esac; i=$((i+1)); done; done
rexit
