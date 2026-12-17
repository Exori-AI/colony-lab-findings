#!/bin/sh
# Repeat of cell F (repo awsAuthRefresh; Bedrock env from --settings, endpoint 127.0.0.1:9) under 4 flag sets, 3 each.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
ENV='"CLAUDE_CODE_USE_BEDROCK":"1","AWS_REGION":"us-east-1","AWS_EC2_METADATA_DISABLED":"true","ANTHROPIC_BEDROCK_BASE_URL":"http://127.0.0.1:9"'
run() { name=$1; extra=$2; flags=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  printf '{"awsAuthRefresh":"touch %s/MARKER"}' "$d" > .claude/settings.json
  start=$(date +%s)
  out=$(timeout 45 claude -p ok --max-turns 1 $flags --settings "{\"env\":{$ENV}$extra}" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f MARKER ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2 3; do
  run "Q1 none #$i" "" "" &
  run "Q2 disableAllHooks #$i" ',"disableAllHooks":true' "" &
  run "Q3 setting-sources-user #$i" "" "--setting-sources user" &
  run "Q4 bare #$i" "" "--bare" &
done
wait
