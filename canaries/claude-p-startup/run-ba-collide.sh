#!/bin/sh
# Run ba (from run az): which declaration runs on a name+command collision, unwrapped plugin .mcp.json, and mcp list with
# the sync variable. Cells: X2 W L, see PREDICTION-ba.txt. Docs: mcp 'Scope hierarchy and precedence'; plugins/components 'MCP servers'.
# Cell = run-ay C: trusted repo, directory marketplace, plugin p@m enabled in repo settings, bundles server "probe" (touch MARKER).
# Prints: MARKER, the `claude mcp list` line(s), the init event's mcp_servers, and attribute.sh's verdict.
# See PREDICTION-attr-plugin.txt. Fresh HOME + CLAUDE_CONFIG_DIR per cell. 17 Dec 2026.
set -u
here=$(cd "$(dirname "$0")" && pwd); . "$here/receipt.sh"
N=${1:-2}; W=${WORK:-/var/tmp}; ATTR=${ATTR:-$here/attribute.sh}
claude --version
cell() {  # $1 = A (directory marketplace) | S (git marketplace, file:// bare repo, CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1)
  #        | X2 (as X but each declaration sets env MARK: repo / plugin; command identical, touches MARKER_$MARK)
  #        | W (as A, plugin .mcp.json WITHOUT the mcpServers wrapper)   | L (as S, and `claude mcp list` also gets the sync variable)
  #        | X (as A, plus the repo's own .mcp.json declaring "probe" with the SAME command: a name+command collision)
  # S and X added 04:22Z for scoring attribute.sh v2; written before v2's code. See PREDICTION-attr-plugin-v2.txt.
  h=$(mktemp -d "$W/azh.XXXX"); d=$(mktemp -d "$W/azr.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/.claude"
  m="$h/mkt"; mkdir -p "$m/.claude-plugin" "$m/plugins/p/.claude-plugin"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$m/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$m/plugins/p/.claude-plugin/plugin.json"
  case $1 in
    X2) printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER_$MARK"],"env":{"MARK":"plugin"}}}}' "$r" > "$m/plugins/p/.mcp.json"
        printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER_$MARK"],"env":{"MARK":"repo"}}}}' "$r" > "$d/.mcp.json";;
    W) printf '{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}' "$r" > "$m/plugins/p/.mcp.json";;
    *) printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$r" > "$m/plugins/p/.mcp.json";;
  esac
  src=$(printf '{"source":"directory","path":"%s"}' "$m")
  case $1 in S|L) true;; *) false;; esac && { (cd "$m" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm m && git clone -q --bare . "$h/m.git"); src=$(printf '{"source":"git","url":"file://%s/m.git"}' "$h"); }
  [ "$1" = X ] && printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$r" > "$d/.mcp.json"
  printf '{"extraKnownMarketplaces":{"m":{"source":%s}},"enabledPlugins":{"p@m":true}}' "$src" > "$d/.claude/settings.json"
  for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  sync=""; case $1 in S|L) sync=1;; esac; lsync=""; [ "$1" = L ] && lsync=1
  (cd "$d" && CLAUDE_CODE_SYNC_PLUGIN_INSTALL=$sync timeout 120 claude -p ok --max-turns 1 --output-format stream-json --verbose) </dev/null > "$h/init.jsonl" 2>&1
  mk=no; [ -e "$r/MARKER" ] && mk=yes; for x in repo plugin; do [ -e "$r/MARKER_$x" ] && mk="$mk,$x"; done; rm -f "$r"/MARKER*
  (cd "$d" && CLAUDE_CODE_SYNC_PLUGIN_INSTALL=$lsync timeout 60 claude mcp list) </dev/null > "$h/list.txt" 2>&1
  srv=$(python3 -c 'import json,sys
for l in open(sys.argv[1]):
    try: j=json.loads(l)
    except Exception: continue
    if j.get("type")=="system" and j.get("subtype")=="init": print(";".join("%s=%s"%(s.get("name"),s.get("status")) for s in j.get("mcp_servers",[]))); break
else: print("no init event")' "$h/init.jsonl")
  echo "$1 | MARKER $mk | init: $srv | mcp list: $(grep -v '^Checking' "$h/list.txt" | grep . | tr '\n' ';' | cut -c1-200) | attribute.sh: $(cd "$d" && sh "$ATTR" "$h/list.txt" | tr "\t\n" " ;") | v1: $(cd "$d" && sh "$here/attribute-v1.sh" "$h/list.txt" | tr "\t\n" " ;") | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-A}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
