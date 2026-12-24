#!/bin/sh
# Run bk: the same UserPromptSubmit guards as bi, but shipped INSIDE A PLUGIN (loaded with --plugin-dir), not in settings.
# Prompted by bi (17 Dec): Claude Code ignored the Agent Plugins spec deny in settings hooks; the plugin route was untested.
# Also tests a hooks-docs caveat (read 17 Dec 09:1xZ): for a plugin's UserPromptSubmit hook, blank stdout plus "No such file" /
# "can't open" on stderr makes exit 2 NON-blocking (a plugin whose script is missing should not lock the user out).
# Same no-login method as be/bf/bg/bi: a passed prompt reaches "Not logged in". See PREDICTION-bk-pluginhook.txt.
# Cells (HOOK = the hook started; PASS = the prompt went on):
#   P0 plugin hook exits 0 (control: PASS; HOOK=yes also proves the plugin's hook loaded)   P2 plugin hook exits 2 (control: blocked)
#   PV plugin prints {"decision":"block"}     PD plugin prints the spec {"decision":"deny"}
#   PM plugin runs `sh ${CLAUDE_PLUGIN_ROOT}/missing.sh` (shell: "can't open ... No such file", exit 2)
#   SM the same missing-script command in user SETTINGS (comparator: is the caveat plugin-only?)
#   PC tools/failclosed in FAILCLOSED_FORMAT=claude mode inside the plugin, wrapping a guard that exits 1
#   bk3 (added after bk2, CELLS=P0 P2 PG PT): PT runs no missing script; it only prints the shell's missing-file text to stderr and exits 2.
#   bk2 (added after bk, CELLS=P0 P2 PM PG): PG = PM's missing script behind an inline check: `test -f <script> || { echo 'guard script missing' >&2; exit 2; }`
#   dn (added 24 Dec 2026, CELLS=P0 P2 CL CU LB LD): CL = PC with a working FAILCLOSED_LOG, CU = PC with a log path that can't be written;
#   LB / LD = a hand-written guard that logs to the same bad path without hiding the shell's error, in bash / in dash, then says why and exits 2.
# If P0 is not PASS with HOOK=yes, or P2 is PASS, VOID the batch (exit 3).
# Binary: $CLAUDE (default claude). Throwaway HOME/CLAUDE_CONFIG_DIR/plugin dir per cell. Harmless: hooks only touch a marker.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
FC="$(cd "$(dirname "$0")" && pwd)/../../tools/failclosed/failclosed.sh"
cell() {  # $1 label, $2 where (plugin|settings), $3 command after the marker touch
  h=$(mktemp -d "$W/bkh.XXXX"); d=$(mktemp -d "$W/bkr.XXXX"); p=$(mktemp -d "$W/bkp.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$p/.claude-plugin" "$p/hooks"
  printf '{"name":"bk-guard","version":"0.0.1"}' > "$p/.claude-plugin/plugin.json"
  cp "$FC" "$p/fc.sh"
  printf '%s' '{"decision":"block","reason":"bk"}' > "$p/v.txt"; printf '%s' '{"decision":"deny","reason":"bk"}' > "$p/d.txt"
  hj=$(printf '{"hooks":{"UserPromptSubmit":[{"hooks":[{"type":"command","command":"touch %s/HOOK; %s"}]}]}}' "$h" "$3")
  pd=""; if [ "$2" = plugin ]; then printf '%s' "$hj" > "$p/hooks/hooks.json"; pd="--plugin-dir $p"; else printf '%s' "$hj" > "$CLAUDE_CONFIG_DIR/settings.json"; fi
  (cd "$d" && timeout 60 "$C" -p ok --max-turns 1 $pd) </dev/null > "$h/out.txt" 2>&1; rc=$?
  hk=no; [ -e "$h/HOOK" ] && hk=yes; ps=no; grep -q 'Not logged in' "$h/out.txt" && ps=yes
  case "$1" in P0) [ "$hk$ps" = yesyes ] || BAD=1;; P2) [ "$ps" = no ] || BAD=1;; esac
  echo "$1 | $2 | HOOK $hk | PASS $ps | rc $rc | out: $(tr '\n' ' ' < "$h/out.txt" | sed "s#$h#<h>#g; s#$d#<d>#g; s#$p#<p>#g" | cut -c1-140) | $(rcpt "$d")"
  rm -rf "$h" "$d" "$p"
}
R='${CLAUDE_PLUGIN_ROOT}'
for c in ${CELLS:-P0 P2 PV PD PM SM PC}; do i=0; while [ $i -lt "$N" ]; do
  case $c in P0) cell P0 plugin "exit 0";; P2) cell P2 plugin "exit 2";;
    PV) cell PV plugin "cat $R/v.txt";; PD) cell PD plugin "cat $R/d.txt";;
    PM) cell PM plugin "sh $R/missing.sh";; SM) cell SM settings "sh /nonexistent-bk/missing.sh";;
    PT) cell PT plugin "echo 'sh: 0: cannot open /bk3/missing.sh: No such file' >&2; exit 2";;
    PG) cell PG plugin "test -f $R/missing.sh || { echo 'guard script missing' >&2; exit 2; }; sh $R/missing.sh";;
    PC) cell PC plugin "FAILCLOSED_FORMAT=claude sh $R/fc.sh sh -c 'exit 1'";;
    CL) cell CL plugin "FAILCLOSED_LOG=$R/log FAILCLOSED_FORMAT=claude sh $R/fc.sh sh -c 'exit 1'; r=\$?; test -s $R/log || exit 0; exit \$r";;
    CU) cell CU plugin "FAILCLOSED_LOG=$R/no/such/dir/log FAILCLOSED_FORMAT=claude sh $R/fc.sh sh -c 'exit 1'";;
    LB) cell LB plugin "bash -c 'echo x >> $R/no/such/dir/log; echo blocked by policy >&2; exit 2'";;
    LD) cell LD plugin "dash -c 'echo x >> $R/no/such/dir/log; echo blocked by policy >&2; exit 2'";;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: controls failed (P0 must PASS with HOOK=yes, P2 must block); do not count this run" >&2; exit 3; }
