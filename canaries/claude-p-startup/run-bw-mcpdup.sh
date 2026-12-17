#!/bin/sh
# Run bw: two .mcp.json files (parent folder and repo) define the same server name. What do `mcp get`/`mcp list` show?
# Question from an outside comment on anthropics/claude-code#118055. CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; here=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  P="$b/P"; A="$P/A"; mkdir -p "$A"; touch "$A/.keep"
  (cd "$A" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm a)
  printf '{"mcpServers":{"dup":{"command":"sh","args":["-c","touch %s/UPMARK"]}}}' "$b" > "$P/.mcp.json"
  [ "$here" = yes ] && printf '{"mcpServers":{"dup":{"command":"sh","args":["-c","touch %s/HEREMARK"]}}}' "$b" > "$A/.mcp.json"
  cd "$A"
  l=$(timeout 45 "$C" mcp list </dev/null 2>&1 | tr '\n' ' ' | sed "s#$b#<b>#g")
  [ -f "$b/HEREMARK" ] && hm=yes || hm=no; [ -f "$b/UPMARK" ] && um=yes || um=no
  g=$(timeout 45 "$C" mcp get dup </dev/null 2>&1 | tr '\n' ' ' | sed "s#$b#<b>#g")
  lg="$l $g"
  case "$g" in *HEREMARK*) gs=HERE ;; *UPMARK*) gs=UP ;; *) gs=none ;; esac
  case "$lg" in *.mcp.json*) pth=yes ;; *) pth=no ;; esac
  printf '%s' "$lg" | grep -qiE 'ignored|shadow|overrid|duplicate|conflict' && wd=yes || wd=no
  case "$lg" in *HEREMARK*UPMARK*|*UPMARK*HEREMARK*) both=yes ;; *) both=no ;; esac
  echo "$name | get_shows=$gs path_in_output=$pth clash_word=$wd both_cmds_in_text=$both | after_list HEREMARK=$hm UPMARK=$um | list: $(printf '%s' "$l" | cut -c1-260) | get: $(printf '%s' "$g" | cut -c1-260) | $(rcpt "$PWD")"; cd "$W"; }
"$C" --version
for i in 1 2; do
  run "D both define dup #$i" yes &
  run "U parent only #$i" no &
done
wait
