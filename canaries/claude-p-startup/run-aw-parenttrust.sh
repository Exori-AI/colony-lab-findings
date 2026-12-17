#!/bin/sh
# Run aw: parent folder trusted, child with a repo SessionStart hook; interactive, nothing pressed. See PREDICTION-aw-parenttrust.txt. Harmless (touch MARKER).
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
set -u; W=${WORK:-/var/tmp}; claude --version
for C in ${CELLS:-PN PP}; do
  h=$(mktemp -d "$W/awh.XXXX"); p=$(mktemp -d "$W/awp.XXXX"); d="$p/child"; mkdir -p "$d/.claude" "$h/.claude"; [ "$C" = PN ] && git -C "$d" init -q
  pr=$(cd "$p" && pwd -P); r=$(cd "$d" && pwd -P)
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$r" > "$d/.claude/settings.json"
  for f in "$h/.claude.json" "$h/.claude/.claude.json"; do printf '{"hasCompletedOnboarding":true,"theme":"dark","projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$pr" > "$f"; done
  (cd "$d" && HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude" TERM=xterm-256color timeout -s KILL 12 script -qfc "stty cols 220 rows 50; claude" "$h/s.raw") </dev/null >/dev/null 2>&1
  m=no; [ -e "$r/MARKER" ] && m=yes; dl=no; sed 's/\x1b\[[0-9;?]*[a-zA-Z]//g' "$h/s.raw" | tr -d ' \r\n' | grep -a -q -i "trustthisfolder" && dl=yes
  echo "$C | MARKER $m | trust dialog $dl | $(CLAUDE_CONFIG_DIR="$h/.claude"; rcpt "$d")"; rm -rf "$h" "$p"
done
