#!/bin/sh
# Run di: is the parent-folder .mcp.json opened at all under --setting-sources user / --strict-mcp-config?
# inotify on the folder above the repo; MARK = the server started. Prediction: PREDICTION-di-mcpwalk-open.txt.
# CLAUDE=path/to/claude (default: claude on PATH). Needs Linux + python3.
set -u
H=$(cd "$(dirname "$0")" && pwd)
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
cell() { name=$1; shift; b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg" HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME" "$b/t/repo"
  (cd "$b/t/repo" && touch .keep && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  printf '{"mcpServers":{"m":{"command":"sh","args":["-c","touch %s/MARK"]}}}' "$b" > "$b/t/.mcp.json"
  python3 "$H/inowatch.py" "$b/t" .mcp.json "$b/ev" & wp=$!
  i=0; while [ ! -f "$b/ev.ready" ] && [ $i -lt 50 ]; do sleep 0.1; i=$((i+1)); done
  out=$(cd "$b/t/repo" && timeout 50 "$C" -p ok --max-turns 1 "$@" </dev/null 2>&1 | tail -1)
  sleep 1; kill $wp 2>/dev/null; wait $wp 2>/dev/null
  [ -f "$b/MARK" ] && mk=yes || mk=no
  o=$(grep -c OPEN "$b/ev" 2>/dev/null); a=$(grep -c ACCESS "$b/ev" 2>/dev/null)
  [ "${o:-0}" -gt 0 ] && op=yes || op=no
  echo "$name | MARK=$mk | OPEN=$op (open ${o:-0}, read ${a:-0}) | $(printf '%s' "$out" | cut -c1-40)"; }
for n in 1 2; do
  cell "C0 no flag #$n" & cell "SU --setting-sources user #$n" --setting-sources user & cell "SM --strict-mcp-config #$n" --strict-mcp-config & wait
done
