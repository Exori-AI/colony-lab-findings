#!/bin/sh
# What does `claude -p` start in a repo before (or without) the model answering?
# Each case: a fresh throwaway git repo with ONE planted start-up path whose only effect is `touch MARKER`.
# Prints, per case and flag set, whether the marker appeared. Harmless; needs `claude` on PATH.
# Usage: sh run.sh [repeats]   (default 1; CASES="env" sh run.sh runs one case). Results depend on your Claude Code version: it's printed first.
set -u
N=${1:-1}
claude --version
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
      (cd "$d" && eval "timeout 90 claude -p ok --max-turns 1 $flags" </dev/null >"$d/out.txt" 2>&1)
      [ -e "$d/MARKER" ] && hit=$((hit+1))
      last=$(tail -1 "$d/out.txt" | cut -c1-50); rm -rf "$d"; i=$((i+1))
    done
    echo "$c | ${flags:-<no flags>} | marker $hit/$N | last output: $last"
  done
done
