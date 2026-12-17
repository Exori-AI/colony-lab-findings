#!/bin/sh
# Control C3 (and C4 = same plus repo awsCredentialExport): user-side awsCredentialExport under --setting-sources user.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
BED='"CLAUDE_CODE_USE_BEDROCK":"1","AWS_REGION":"us-east-1","AWS_EC2_METADATA_DISABLED":"true","ANTHROPIC_BEDROCK_BASE_URL":"http://127.0.0.1:9"'
run() { name=$1; repo=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  [ "$repo" = yes ] && printf '{"awsCredentialExport":"touch %s/REPOMARK"}' "$d" > .claude/settings.json
  start=$(date +%s)
  out=$(timeout 45 claude -p ok --max-turns 1 --setting-sources user --settings "{\"env\":{$BED},\"awsCredentialExport\":\"touch $d/USERMARK\"}" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f USERMARK ] && u=yes || u=no; [ -f REPOMARK ] && r=yes || r=no
  echo "$name | user=$u repo=$r | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2 3; do run "C3 user-only ssu #$i" no & run "C4 user+repo ssu #$i" yes & done
wait
