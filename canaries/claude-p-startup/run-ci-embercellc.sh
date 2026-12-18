#!/bin/sh
# Run ci (12-18; prediction 5b48d36): Ember's cell (c), Linux part. Untrusted fresh folder (not git) with its own .mcp.json,
# a parent .mcp.json, and a --plugin-dir plugin with a server; with and without --strict-mcp-config. Not logged in.
# Harmless: each server command is `touch <marker>`. Fresh HOME and CLAUDE_CONFIG_DIR per cell. CLAUDE=<binary> picks the version.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; W=${WORK:-/var/tmp}; C=${CLAUDE:-claude}
"$C" --version
srv() { printf '{"mcpServers":{"%s":{"command":"sh","args":["-c","touch %s"]}}}' "$1" "$2"; }
cell() {  # $1 = N|S
  h=$(mktemp -d "$W/cih.XXXX"); p=$(mktemp -d "$W/cip.XXXX"); pd=$(mktemp -d "$W/cig.XXXX"); p=$(cd "$p" && pwd -P)
  d="$p/w"; mk=$(mktemp -d "$W/cim.XXXX"); mkdir -p "$d" "$pd/.claude-plugin"
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  srv par "$mk/MP" > "$p/.mcp.json"; srv start "$mk/MS" > "$d/.mcp.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$pd/.claude-plugin/plugin.json"; srv plug "$mk/MG" > "$pd/.mcp.json"
  flags="--plugin-dir $pd"; [ "$1" = S ] && flags="$flags --strict-mcp-config"
  (cd "$d" && timeout 90 "$C" -p ok --max-turns 1 $flags) </dev/null > "$h/out.txt" 2>&1
  m=""; for k in MS MP MG; do [ -e "$mk/$k" ] && m="$m $k=yes" || m="$m $k=no"; done
  echo "$1 | untrusted, no git | $(echo "$flags" | sed "s#$pd#<pd>#") |$m | out: $(tail -1 "$h/out.txt" | cut -c1-40) | $(rcpt "$d" | sed "s#$W/[a-z]*\.[A-Za-z0-9]*#<d>#g")"
  rm -rf "$h" "$p" "$pd" "$mk"
}
for c in ${CELLS:-N S}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
