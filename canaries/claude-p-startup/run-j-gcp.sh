#!/bin/sh
# Ninth run: repo gcpAuthRefresh for a Vertex user under no flags, --bare, --setting-sources user + controls.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
VTX='"CLAUDE_CODE_USE_VERTEX":"1","CLOUD_ML_REGION":"us-east5","ANTHROPIC_VERTEX_PROJECT_ID":"canary-test","ANTHROPIC_VERTEX_BASE_URL":"http://127.0.0.1:9"'
run() { name=$1; flags=$2; repo=$3; user=$4
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  [ "$repo" = yes ] && printf '{"gcpAuthRefresh":"touch %s/REPOMARK"}' "$d" > .claude/settings.json
  ux=""; [ "$user" = yes ] && ux=",\"gcpAuthRefresh\":\"touch $d/USERMARK\""
  start=$(date +%s)
  out=$(timeout 60 claude -p ok --max-turns 1 $flags --settings "{\"env\":{$VTX}$ux}" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f REPOMARK ] && r=yes || r=no; [ -f USERMARK ] && u=yes || u=no
  echo "$name | repo=$r user=$u | ${t}s | $(printf '%s' "$out" | cut -c1-100) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2 3; do
  run "C6 user none #$i" "" no yes &
  run "G1 repo none #$i" "" yes no &
  run "G2 repo bare #$i" "--bare" yes no &
  run "G3 repo ssu #$i" "--setting-sources user" yes no &
done
run "C7 user+repo ssu #1" "--setting-sources user" yes yes &
run "C7 user+repo ssu #2" "--setting-sources user" yes yes &
wait
