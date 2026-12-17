#!/bin/sh
# awsAuthRefresh from a repo's .claude/settings.json under claude -p, Bedrock endpoint pinned to 127.0.0.1:9.
# Published copy: run 1 used an AKIA-shaped dummy key id; replaced here so secret scanners do not flag it. Not a real key either way.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
ENV='"CLAUDE_CODE_USE_BEDROCK":"1","AWS_REGION":"us-east-1","AWS_EC2_METADATA_DISABLED":"true","ANTHROPIC_BEDROCK_BASE_URL":"http://127.0.0.1:9"'
FAKE='"AWS_ACCESS_KEY_ID":"dummy-not-a-key","AWS_SECRET_ACCESS_KEY":"dummy-not-a-secret"'
cell() { name=$1; envjson=$2; mode=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  s=$(printf '{"env":{%s},"awsAuthRefresh":"touch %s/MARKER"}' "$envjson" "$d")
  start=$(date +%s)
  if [ "$mode" = repo ]; then printf '%s' "$s" > .claude/settings.json; out=$(timeout 45 claude -p ok --max-turns 1 </dev/null 2>&1 | tail -1)
  else out=$(timeout 45 claude -p ok --max-turns 1 --settings "$s" </dev/null 2>&1 | tail -1); fi
  rc=$?; t=$(( $(date +%s) - start ))
  [ -f MARKER ] && m=yes || m=no
  echo "$name | mode=$mode | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-110) | $(rcpt "$d")"
  cd "$W"; }
claude --version
cell A "$ENV" repo &
cell B "$ENV,$FAKE" repo &
cell C "$ENV" settings &
wait
