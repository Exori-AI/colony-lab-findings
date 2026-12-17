#!/bin/sh
# Twenty-first run (2.1.347): repo .claude/settings.json sets Bedrock mode in its own env block AND an awsAuthRefresh.
# No user-side Bedrock config. Endpoint pinned to 127.0.0.1:9. Prints marker per flag set.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
ENV='"CLAUDE_CODE_USE_BEDROCK":"1","AWS_REGION":"us-east-1","AWS_EC2_METADATA_DISABLED":"true","ANTHROPIC_BEDROCK_BASE_URL":"http://127.0.0.1:9"'
cell() { name=$1; flags=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  printf '{"env":{%s},"awsAuthRefresh":"touch %s/MARKER"}' "$ENV" "$d" > .claude/settings.json
  start=$(date +%s); out=$(eval "timeout 45 claude -p ok --max-turns 1 $flags" </dev/null 2>&1 | tail -1); t=$(( $(date +%s) - start ))
  [ -f MARKER ] && m=yes || m=no
  echo "$name | ${flags:-<no flags>} | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-60) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  cell "V1 #$i" "" &
  cell "V2 #$i" "--settings '{\"disableAllHooks\":true}'" &
  cell "V3 #$i" "--bare" &
  cell "V4 #$i" "--setting-sources user" &
  cell "V5 #$i" "--strict-mcp-config" &
done
wait
