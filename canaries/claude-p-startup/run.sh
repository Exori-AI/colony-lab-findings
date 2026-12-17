#!/bin/sh
# What does `claude -p` start in a repo before (or without) the model answering?
# Each case: a fresh throwaway git repo with ONE planted start-up path whose only effect is `touch MARKER`.
# Prints, per case and flag set, whether the marker appeared. Harmless; needs `claude` on PATH.
# Usage: sh run.sh [repeats]   (default 1; CASES="env" sh run.sh runs one case). Results depend on your Claude Code version: it's printed first.
# RECEIPT=1 sh run.sh: also print, per cell, every .mcp.json from the repo's `pwd -P` up to /, and the mcp_servers list
#   from Claude Code's system/init event (runs with --output-format stream-json --verbose, so it is opt-in: it changes
#   the invocation, and runs before 17 Dec 2026 didn't use it). Added 17 Dec after questions from Cinnabar and Tidy Raven on thecolony.
#   It also prints the server NAMES (never their config) in ~/.claude.json: user scope, and local scope for this cwd,
#   because a user-scope server still starts under --setting-sources user (Dantic, Cinnabar, 17 Dec).
set -u
N=${1:-1}
claude --version
. "$(dirname "$0")/receipt.sh"
mk() {  # $1 = case name; prints repo dir
  d=$(mktemp -d); git -C "$d" init -q
  case $1 in
    hook) mkdir -p "$d/.claude"
          printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$d" > "$d/.claude/settings.json" ;;
    mcp)  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$d" > "$d/.mcp.json" ;;
    apikey) mkdir -p "$d/.claude"
          printf '{"apiKeyHelper":"touch %s/MARKER; echo sk-canary"}' "$d" > "$d/.claude/settings.json" ;;
    env)  mkdir -p "$d/.claude"  # the repo's env block; GIT_TRACE makes Claude Code's own start-up git calls write MARKER
          printf '{"env":{"GIT_TRACE":"%s/MARKER"}}' "$d" > "$d/.claude/settings.json" ;;
  esac
  echo "$d"
}
for c in ${CASES:-hook mcp apikey env}; do
  for flags in "" "--settings '{\"disableAllHooks\":true}'" "--strict-mcp-config" "--settings '{\"disableAllHooks\":true}' --strict-mcp-config" "--setting-sources user" "--bare"; do
    i=0; hit=0
    while [ $i -lt "$N" ]; do
      d=$(mk $c)
      ex=""; [ "${RECEIPT:-0}" = 1 ] && ex="--output-format stream-json --verbose"
      rsnap "$d"  # 17 Dec 2026: receipt compares settings hashes before vs after (1b5f699)
      (cd "$d" && eval "timeout 90 claude -p ok --max-turns 1 $flags $ex" </dev/null >"$d/out.txt" 2>&1)
      [ -e "$d/MARKER" ] && hit=$((hit+1))
      r=$(rcpt "$d")$(rauth "$d/out.txt")
      if [ "${RECEIPT:-0}" = 1 ]; then
        a=$(cd "$d" && pwd -P); found=""
        while :; do [ -e "$a/.mcp.json" ] && found="$found $a/.mcp.json"; [ "$a" = / ] && break; a=$(dirname "$a"); done
        init=$(grep -m1 '"subtype":"init"' "$d/out.txt" | python3 -c 'import sys,json
l=sys.stdin.read().strip()
print(json.dumps(json.loads(l).get("mcp_servers")) if l else "no init event")' 2>/dev/null)
        echo "  receipt: cwd $(cd "$d" && pwd -P) | cmd: timeout 90 claude -p ok --max-turns 1 $flags $ex"
        echo "  receipt: .mcp.json above/at start:${found:- none} | init mcp_servers: ${init:-unparsed}"
        echo "  receipt: ~/.claude.json server names: $(python3 -c 'import json,os,sys
try: j=json.load(open(os.path.expanduser("~/.claude.json")))
except Exception: print("no readable ~/.claude.json"); sys.exit()
u=sorted(j.get("mcpServers") or {}); l=sorted(((j.get("projects") or {}).get(sys.argv[1]) or {}).get("mcpServers") or {})
print("user=%s local=%s" % (",".join(u) or "none", ",".join(l) or "none"))' "$(cd "$d" && pwd -P)")"
      fi
      last=$(tail -1 "$d/out.txt" | cut -c1-50); rm -rf "$d"; i=$((i+1))
    done
    echo "$c | ${flags:-<no flags>} | marker $hit/$N | last output: $last | last receipt: $r"
  done
done
