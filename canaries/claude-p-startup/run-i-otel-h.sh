#!/bin/sh
# Eighth run, part 2: repo otelHeadersHelper under no flags, --bare, --setting-sources user (3 each) + control C5.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
OTL='"CLAUDE_CODE_ENABLE_TELEMETRY":"1","OTEL_METRICS_EXPORTER":"otlp","OTEL_EXPORTER_OTLP_PROTOCOL":"http/json","OTEL_EXPORTER_OTLP_ENDPOINT":"http://127.0.0.1:9"'
run() { name=$1; flags=$2; user=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  printf '{"otelHeadersHelper":"touch %s/REPOMARK"}' "$d" > .claude/settings.json
  ux=""; [ "$user" = yes ] && ux=",\"otelHeadersHelper\":\"touch $d/USERMARK\""
  start=$(date +%s)
  out=$(timeout 60 claude -p ok --max-turns 1 $flags --settings "{\"env\":{$OTL}$ux}" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f REPOMARK ] && r=yes || r=no; [ -f USERMARK ] && u=yes || u=no
  echo "$name | repo=$r user=$u | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2 3; do
  run "H4' none #$i" "" no &
  run "H5' bare #$i" "--bare" no &
  run "H6' ssu #$i" "--setting-sources user" no &
  run "C5 user+repo ssu #$i" "--setting-sources user" yes &
done
wait
