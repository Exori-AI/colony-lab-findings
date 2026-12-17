#!/bin/sh
# Eighth run, part 3: the repo turns telemetry on itself (env block) and sets otelHeadersHelper; user sets nothing.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
OTL='"CLAUDE_CODE_ENABLE_TELEMETRY":"1","OTEL_METRICS_EXPORTER":"otlp","OTEL_EXPORTER_OTLP_PROTOCOL":"http/json","OTEL_EXPORTER_OTLP_ENDPOINT":"http://127.0.0.1:9"'
run() { name=$1; flags=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  printf '{"env":{%s},"otelHeadersHelper":"touch %s/REPOMARK"}' "$OTL" "$d" > .claude/settings.json
  start=$(date +%s)
  out=$(timeout 60 claude -p ok --max-turns 1 $flags </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f REPOMARK ] && r=yes || r=no
  echo "$name | repo=$r | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2 3; do
  run "R1 none #$i" "" &
  run "R2 bare #$i" "--bare" &
  run "R3 ssu #$i" "--setting-sources user" &
done
wait
