#!/bin/sh
# Run cn (12-18; prediction afc1648): does a PLUGIN's UserPromptSubmit hook follow the hooks doc's missing-script rule
# (blank stdout + "No such file"/"can't open" on stderr => exit 2 non-blocking)? Run ch only tested a user-level one.
# Plugin loaded with --plugin-dir (as run bn). Stub model via run-fakeapi.sh: it always asks for one Bash call, so
# TOOLRAN=yes means the prompt went through. UPS=yes means the hook started. Cells in PREDICTION-cn-plugin-ups.txt.
# Harmless: the only tool call is `touch` in a temp dir. Throwaway HOME/CLAUDE_CONFIG_DIR/plugin dir per cell.
# Usage: run-fakeapi.sh run-cn-plugin-ups.sh <N>
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 plugin|user, $3 hook script body
  h=$(mktemp -d "$W/cnh.XXXX"); d=$(mktemp -d "$W/cnr.XXXX"); p=$(mktemp -d "$W/cnp.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$p/.claude-plugin" "$p/hooks"
  printf 'touch "%s/UPS"\n%s\n' "$h" "$3" > "$p/h.sh"
  printf '{"name":"cn-ups","version":"0.0.1"}' > "$p/.claude-plugin/plugin.json"
  pd=""
  if [ "$2" = plugin ]; then
    printf '{"hooks":{"UserPromptSubmit":[{"hooks":[{"type":"command","command":"sh ${CLAUDE_PLUGIN_ROOT}/h.sh"}]}]}}' > "$p/hooks/hooks.json"
    pd="--plugin-dir $p"
  else
    printf '{"hooks":{"UserPromptSubmit":[{"hooks":[{"type":"command","command":"sh %s/h.sh"}]}]}}' "$p" > "$CLAUDE_CONFIG_DIR/settings.json"
  fi
  (cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 $pd) </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes; up=no; [ -e "$h/UPS" ] && up=yes
  case "$1" in U0) [ "$tr$up" = yesyes ] || BAD=1;; U1) [ "$tr$up" = noyes ] || BAD=1;; esac
  v=""; [ "$up" = yes ] || v=" VOID-CELL"
  echo "$1 | TOOLRAN=$tr UPS=$up$v | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-90) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  rm -rf "$h" "$d" "$p"
}
NSF='echo "cat: /x: No such file or directory" >&2'
for c in ${CELLS:-U0 U1 U2 U3 U4 U5}; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    U0) cell U0 plugin 'exit 0';;
    U1) cell U1 plugin 'echo "prompt rejected" >&2; exit 2';;
    U2) cell U2 plugin "$NSF; exit 2";;
    U3) cell U3 plugin "echo \"python3: can't open file '/x'\" >&2; exit 2";;
    U4) cell U4 plugin "echo x; $NSF; exit 2";;
    U5) cell U5 user "$NSF; exit 2";;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: controls failed (U0 must run with UPS=yes, U1 must block with UPS=yes); do not count this run" >&2; exit 3; }
rexit
