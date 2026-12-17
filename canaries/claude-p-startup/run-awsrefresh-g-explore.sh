#!/bin/sh
# Exploratory, NOT predicted. D: repo env only, no helper. E: --settings env only, no helper. F: repo helper only, env via --settings.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
ENV='"CLAUDE_CODE_USE_BEDROCK":"1","AWS_REGION":"us-east-1","AWS_EC2_METADATA_DISABLED":"true","ANTHROPIC_BEDROCK_BASE_URL":"http://127.0.0.1:9"'
run() { name=$1; repojson=$2; flagjson=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  [ -n "$repojson" ] && printf '%s' "$repojson" | sed "s|@D@|$d|g" > .claude/settings.json
  start=$(date +%s)
  if [ -n "$flagjson" ]; then out=$(timeout 45 claude -p ok --max-turns 1 --settings "$(printf '%s' "$flagjson" | sed "s|@D@|$d|g")" </dev/null 2>&1 | tail -1)
  else out=$(timeout 45 claude -p ok --max-turns 1 </dev/null 2>&1 | tail -1); fi
  t=$(( $(date +%s) - start )); [ -f MARKER ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-110) | $(rcpt "$PWD")"; cd "$W"; }
run D "{\"env\":{$ENV}}" "" &
run E "" "{\"env\":{$ENV}}" &
run F '{"awsAuthRefresh":"touch @D@/MARKER"}' "{\"env\":{$ENV}}" &
wait
