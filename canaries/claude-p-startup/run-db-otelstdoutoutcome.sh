#!/bin/sh
# Run db (12-18; prediction pushed alone first): is OTel stdout_chars set by the Stop hook's outcome, its JSON, or stderr?
# Stop hook acts only on its first run (later runs exit 0 silently), as in cx.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 label, $2 body run on the hook's FIRST invocation only, $3 rep
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  cat > "$cfg/stop.sh" <<H
[ -e "$cfg/BLOCKED1" ] && exit 0
touch "$cfg/BLOCKED1"
$2
H
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"sh %s"}]}]}}' "$cfg/stop.sh" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg" CLAUDE_CODE_ENABLE_TELEMETRY=1 OTEL_LOGS_EXPORTER=console OTEL_METRICS_EXPORTER=none OTEL_TRACES_EXPORTER=none OTEL_LOGS_EXPORT_INTERVAL=500; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  r=$(python3 -c 'import re,sys
t=open(sys.argv[1]).read()
for b in t.split("body: \"claude_code.hook_execution_complete\"")[1:]:
  a=b[:b.find("\n  },")]
  if "Stop" not in a: continue
  g=lambda k: (re.search(r"\b"+k+r"\"?: \"?([^\",\n]*)", a) or [None,"NA"])[1]
  print("SC=%s NB=%s NN=%s NS=%s" % (g("stdout_chars"), g("num_blocking"), g("num_non_blocking_error"), g("num_success"))); break
else: print("SC=VOID")' "$d/out.txt")
  echo "$1 | $r | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
for c in PE JS JB T2; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    PE) cell PE "echo hello; echo warn >&2; exit 0" $i ;;
    JS) cell JS "echo '{\"continue\":true}'; echo warn >&2; exit 0" $i ;;
    JB) cell JB "echo '{\"decision\":\"block\",\"reason\":\"x\"}'; exit 0" $i ;;
    T2) cell T2 "echo 'Checks failed'; echo warn >&2; exit 2" $i ;;
  esac; i=$((i+1)); done; done
rexit
