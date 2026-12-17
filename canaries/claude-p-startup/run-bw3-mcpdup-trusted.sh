#!/bin/sh
# Run bw3: bw2 in a trusted folder with the repo server approved (enabledMcpjsonServers). Which starts, what do list/get show?
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; user=$2; here=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  A="$b/A"; mkdir -p "$A"; touch "$A/.keep"
  (cd "$A" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm a)
  python3 -c "import json,sys; j={'hasCompletedOnboarding':True,'projects':{sys.argv[2]:{'hasTrustDialogAccepted':True}}}; json.dump(j,open(sys.argv[1]+'/.claude.json','w')); json.dump(j,open(sys.argv[3]+'/.claude.json','w'))" "$CLAUDE_CONFIG_DIR" "$A" "$HOME"
  echo '{"enabledMcpjsonServers":["dup"]}' > "$CLAUDE_CONFIG_DIR/settings.json"
  cd "$A"
  [ "$user" = yes ] && timeout 30 "$C" mcp add -s user dup -- sh -c "touch $b/USERMARK" </dev/null >"$b/add.out" 2>&1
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
  sc=$(printf '%s' "$g" | grep -o 'Scope: [A-Za-z ]*' | head -1); st=$(printf '%s' "$g" | grep -o 'Status: [^A-Z]*[A-Za-z ]*' | head -1)
  case "$l" in *"dup: sh -c touch <b>/HEREMARK"*) ll=HERE ;; *"dup: sh -c touch <b>/USERMARK"*) ll=USER ;; *) ll=other ;; esac
  case "$l" in *"Conflicting scopes"*) cf=yes ;; *) cf=no ;; esac
  echo "$name | list_dup_lines=$n both_cmds_in_text=$both clash_word=$wd get_scope='$sc' get_status='$st' list_line=$ll conflict_block=$cf | after -p HEREMARK=$hm USERMARK=$um | add: $(tr '\n' ' ' <"$b/add.out" | sed "s#$b#<b>#g" | cut -c1-120) | list: $(printf '%s' "$l" | cut -c1-240) | get: $(printf '%s' "$g" | cut -c1-240) | -p: $p | $(rcpt "$PWD")"; cd "$W"; }
"$C" --version
for i in 1 2; do
  run "TA trusted+approved user+repo #$i" yes yes &
  run "TC trusted+approved repo only #$i" no yes &
done
wait
