#!/bin/sh
# Eighth run: user-side otelHeadersHelper controls only. Env from --settings. Endpoints 127.0.0.1:9.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
BED='"CLAUDE_CODE_USE_BEDROCK":"1","AWS_REGION":"us-east-1","AWS_EC2_METADATA_DISABLED":"true","ANTHROPIC_BEDROCK_BASE_URL":"http://127.0.0.1:9"'
OTL='"CLAUDE_CODE_ENABLE_TELEMETRY":"1","OTEL_METRICS_EXPORTER":"otlp","OTEL_EXPORTER_OTLP_PROTOCOL":"http/json","OTEL_EXPORTER_OTLP_ENDPOINT":"http://127.0.0.1:9"'
FAST='"OTEL_METRIC_EXPORT_INTERVAL":"1000","OTEL_LOGS_EXPORTER":"otlp","OTEL_LOGS_EXPORT_INTERVAL":"1000"'
# run <name> <user env> <mode: cmd|script>
run() { name=$1; env=$2; mode=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d"; cd "$d"; git init -q
  if [ "$mode" = script ]; then printf '#!/bin/sh\ntouch %s/MARKER\necho "{}"\n' "$d" > "$b/h.sh"; chmod +x "$b/h.sh"; h="$b/h.sh"; else h="touch $d/MARKER"; fi
  start=$(date +%s)
  out=$(timeout 45 claude -p ok --max-turns 1 --settings "{\"env\":{$env},\"otelHeadersHelper\":\"$h\"}" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f MARKER ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "K1 otl #$i" "$OTL" cmd &
  run "K2 otl+bedrock #$i" "$OTL,$BED" cmd &
  run "K3 otl+bedrock+fast #$i" "$OTL,$BED,$FAST" cmd &
  run "K4 otl+bedrock script #$i" "$OTL,$BED" script &
done
wait
