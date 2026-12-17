#!/bin/sh
# Run bn: bk's plugin-shipped guards (loaded with --plugin-dir), moved from UserPromptSubmit to PreToolUse on Bash.
# Run it through run-fakeapi.sh (stub model, no login): the stub always asks for one Bash call, so cells test the CLI and hooks.
# See PREDICTION-bn-plugin-pretool.txt. Cells (TOOLRAN = the Bash call ran; PTU = the hook started):
#   P0 exit 0 (control: runs)   P2 exit 2 (control: blocked)
#   PM sh ${CLAUDE_PLUGIN_ROOT}/missing.sh (dash: "cannot open ... No such file", exit 2)
#   PG PM behind `test -f <script> || { echo 'guard script missing' >&2; exit 2; }`
#   PH prints hookSpecificOutput permissionDecision "deny"   PD prints spec {"decision":"deny"}   PV prints {"decision":"block"}
#   bn2 (added after bn, CELLS=P0 P2 PC PCM): PC = tools/failclosed in FAILCLOSED_FORMAT=claude mode wrapping a guard that exits 1;
#   PCM = the same command with the wrapper missing from the plugin.
# If P0 does not run with PTU=yes, or P2 runs, VOID the batch (exit 3). A PTU=no cell carries VOID-CELL.
# Harmless: the only tool call is `touch` in a temp dir. Throwaway HOME/CLAUDE_CONFIG_DIR/plugin dir per cell. Binary: $CLAUDE.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
FC="$(cd "$(dirname "$0")" && pwd)/../../tools/failclosed/failclosed.sh"
"$C" --version
cell() {  # $1 label, $2 command after the marker touch
  h=$(mktemp -d "$W/bnh.XXXX"); d=$(mktemp -d "$W/bnr.XXXX"); p=$(mktemp -d "$W/bnp.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$p/.claude-plugin" "$p/hooks"
  cp "$FC" "$p/fc.sh"
  printf '{"name":"bn-guard","version":"0.0.1"}' > "$p/.claude-plugin/plugin.json"
  printf '%s' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"bn"}}' > "$p/h.txt"
  printf '%s' '{"decision":"deny","reason":"bn"}' > "$p/d.txt"; printf '%s' '{"decision":"block","reason":"bn"}' > "$p/v.txt"
  printf '{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"touch %s/PTU; %s"}]}]}}' "$h" "$2" > "$p/hooks/hooks.json"
  (cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 --plugin-dir "$p") </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes; pt=no; [ -e "$h/PTU" ] && pt=yes
  case "$1" in P0) [ "$tr$pt" = yesyes ] || BAD=1;; P2) [ "$tr" = no ] && [ "$pt" = yes ] || BAD=1;; esac
  v=""; [ "$pt" = yes ] || v=" VOID-CELL"
  echo "$1 | TOOLRAN=$tr PTU=$pt$v | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-90) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  rm -rf "$h" "$d" "$p"
}
R='${CLAUDE_PLUGIN_ROOT}'
for c in ${CELLS:-P0 P2 PM PG PH PD PV}; do i=0; while [ $i -lt "$N" ]; do
  case $c in P0) cell P0 "exit 0";; P2) cell P2 "exit 2";;
    PM) cell PM "sh $R/missing.sh";;
    PG) cell PG "test -f $R/missing.sh || { echo 'guard script missing' >&2; exit 2; }; sh $R/missing.sh";;
    PH) cell PH "cat $R/h.txt";; PD) cell PD "cat $R/d.txt";; PV) cell PV "cat $R/v.txt";;
    PC) cell PC "FAILCLOSED_FORMAT=claude sh $R/fc.sh sh -c 'exit 1'";; PCM) cell PCM "FAILCLOSED_FORMAT=claude sh $R/nofc.sh sh -c 'exit 1'";;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: controls failed (P0 must run with PTU=yes, P2 must block); do not count this run" >&2; exit 3; }
rexit
