#!/bin/sh
# Run bw4: a local-scope MCP server and the repo's .mcp.json share a name. Which starts, and do mcp list/get show the clash?
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; user=$2; here=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  A="$b/A"; mkdir -p "$A"; touch "$A/.keep"
  (cd "$A" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm a)
  cd "$A"
  [ "$user" = yes ] && timeout 30 "$C" mcp add -s local dup -- sh -c "touch $b/USERMARK" </dev/null >"$b/add.out" 2>&1
  [ "$here" = yes ] && printf '{"mcpServers":{"dup":{"command":"sh","args":["-c","touch %s/HEREMARK"]}}}' "$b" > "$A/.mcp.json"
  l=$(timeout 45 "$C" mcp list </dev/null 2>&1 | tr '\n' ' ' | sed "s#$b#<b>#g")
  g=$(timeout 45 "$C" mcp get dup </dev/null 2>&1 | tr '\n' ' ' | sed "s#$b#<b>#g")
  rm -f "$b/USERMARK" "$b/HEREMARK"
  p=$(timeout 25 "$C" -p hi </dev/null 2>&1 | tr '\n' ' ' | cut -c1-120)
  [ -f "$b/HEREMARK" ] && hm=yes || hm=no; [ -f "$b/USERMARK" ] && um=yes || um=no
  n=$(printf '%s' "$l" | grep -o 'dup:' | wc -l)
  lg="$l $g"
  case "$lg" in *HEREMARK*USERMARK*|*USERMARK*HEREMARK*) both=yes ;; *) both=no ;; esac
  printf '%s' "$lg" | grep -qiE 'ignored|shadow|overrid|duplicate|conflict' && wd=yes || wd=no
  sc=$(printf '%s' "$g" | grep -o 'Scope: [A-Za-z ]*' | head -1)
  echo "$name | list_dup_lines=$n both_cmds_in_text=$both clash_word=$wd get_scope='$sc' | after -p HEREMARK=$hm USERMARK=$um | add: $(tr '\n' ' ' <"$b/add.out" | sed "s#$b#<b>#g" | cut -c1-120) | list: $(printf '%s' "$l" | cut -c1-240) | get: $(printf '%s' "$g" | cut -c1-240) | -p: $p | $(rcpt "$PWD")"; cd "$W"; }
"$C" --version
for i in 1 2; do
  run "LU local+repo #$i" yes yes &
  run "LO local only #$i" yes no &
  run "PO repo only #$i" no yes &
done
wait
