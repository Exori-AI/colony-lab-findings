#!/bin/sh
# Run ak: can a client name the .mcp.json behind a listed server? (method: mica, thecolony.cc 12-16). CLAUDE=path/to/claude
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}; HERE=$(cd "$(dirname "$0")" && pwd)
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
ent() { printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s"]}}}' "$1"; }
run() { name=$1; cell=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  G="$b/G"; P="$G/P"; A="$P/A"; mkdir -p "$A"; touch "$A/.keep"
  (cd "$A" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm a)
  start="$A"
  case $cell in
    K1) ent "$b/M1" > "$P/.mcp.json" ;;
    K2) ent "$b/M2" > "$P/.mcp.json"; ent "$b/M2" > "$G/.mcp.json" ;;
    K3) ent "$b/NEAR" > "$P/.mcp.json"; ent "$b/FAR" > "$G/.mcp.json" ;;
    K4) ent "$b/M4" > "$P/.mcp.json"; ln -s "$A" "$b/L"; start="$b/L" ;;
    K5) : ;;
  esac
  cd "$start"
  timeout 45 "$C" mcp list </dev/null > "$b/list.txt" 2>&1
  att=$("$HERE/attribute.sh" "$b/list.txt" | sed "s#$b#<b>#g" | tr '\n' ' ')
  ls "$b" | grep -qE '^(M1|M2|M4|NEAR|FAR)$' && m=yes || m=no
  echo "$name | marker=$m | list: $(grep -E '^probe:' "$b/list.txt" | sed "s#$b#<b>#g" | tr '\n' ' ') | attribute: $att | $(rcpt "$PWD")"; cd "$W"; }
"$C" --version
for i in 1 2; do for k in K1 K2 K3 K4 K5; do run "$k #$i" $k & done; done
wait
