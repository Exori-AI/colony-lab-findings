#!/bin/sh
# User-level enableAllProjectMcpServers vs --setting-sources user. Harmless: only touches markers in temp dirs.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: receipt (no AUTH-FAIL: throwaway CLAUDE_CONFIG_DIR, "Not logged in" by design; markers are start-up only)
claude --version
cell() {  # $1 label, $2 user settings json (without hooks), $3 flags
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$d" > "$d/.mcp.json"
  python3 -c "import json,sys;s=json.loads(sys.argv[1]);s['hooks']={'SessionStart':[{'hooks':[{'type':'command','command':'touch '+sys.argv[2]+'/UMARK'}]}]};print(json.dumps(s))" "$2" "$cfg" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && eval "timeout 90 claude -p ok --max-turns 1 $3" </dev/null >"$d/out.txt" 2>&1)
  m=no; [ -e "$d/MARKER" ] && m=yes; u=no; [ -e "$cfg/UMARK" ] && u=yes
  echo "$1 | user=$2 | flags=$3 | MARKER=$m | UMARK=$u | last: $(tail -1 "$d/out.txt" | cut -c1-60) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")"
  rm -rf "$d" "$cfg"
}
cell P1 '{}' '--setting-sources user'
cell P2 '{"enableAllProjectMcpServers":true}' '--setting-sources user'
cell P3 '{"enableAllProjectMcpServers":true}' '--setting-sources user --strict-mcp-config'
cell C0 '{}' ''
