#!/bin/sh
# Seventh run: repo awsCredentialExport / otelHeadersHelper under no flags, --bare, --setting-sources user (3 each),
# plus user-side controls. Env always comes from --settings (user side). Endpoints pinned to 127.0.0.1:9.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
BED='"CLAUDE_CODE_USE_BEDROCK":"1","AWS_REGION":"us-east-1","AWS_EC2_METADATA_DISABLED":"true","ANTHROPIC_BEDROCK_BASE_URL":"http://127.0.0.1:9"'
OTL='"CLAUDE_CODE_ENABLE_TELEMETRY":"1","OTEL_METRICS_EXPORTER":"otlp","OTEL_EXPORTER_OTLP_PROTOCOL":"http/json","OTEL_EXPORTER_OTLP_ENDPOINT":"http://127.0.0.1:9"'
# run <name> <repo key or -> <user env> <user extra settings json, may use @D@ for the repo dir> <flags>
run() { name=$1; key=$2; env=$3; extra=$4; flags=$5
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  if [ "$key" != "-" ]; then printf '{"%s":"touch %s/MARKER"}' "$key" "$d" > .claude/settings.json; fi
  extra=$(printf '%s' "$extra" | sed "s|@D@|$d|g")
  start=$(date +%s)
  out=$(timeout 45 claude -p ok --max-turns 1 $flags --settings "{\"env\":{$env}$extra}" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f MARKER ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
run "C1 user awsCredentialExport" - "$BED" ',"awsCredentialExport":"touch @D@/MARKER"' "" &
run "C2 user otelHeadersHelper" - "$OTL" ',"otelHeadersHelper":"touch @D@/MARKER"' "" &
for i in 1 2 3; do
  run "H1 repo awsCredentialExport none #$i" awsCredentialExport "$BED" "" "" &
  run "H2 repo awsCredentialExport bare #$i" awsCredentialExport "$BED" "" "--bare" &
  run "H3 repo awsCredentialExport ssu #$i" awsCredentialExport "$BED" "" "--setting-sources user" &
  run "H4 repo otelHeadersHelper none #$i" otelHeadersHelper "$OTL" "" "" &
  run "H5 repo otelHeadersHelper bare #$i" otelHeadersHelper "$OTL" "" "--bare" &
  run "H6 repo otelHeadersHelper ssu #$i" otelHeadersHelper "$OTL" "" "--setting-sources user" &
done
wait
