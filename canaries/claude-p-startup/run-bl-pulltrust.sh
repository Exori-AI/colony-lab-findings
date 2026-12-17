#!/bin/sh
# Run bl: hook that arrives in an already-trusted repo (as with a git pull). Interactive, nothing pressed. See PREDICTION-bl-pulltrust.txt. Harmless (touch MARKER).
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
set -u; W=${WORK:-/var/tmp}; CL=${CLAUDE:-claude}; $CL --version
G() { git -c user.name=bl -c user.email=bl@example.invalid "$@"; }
launch() { # $1 home $2 dir $3 raw-file
  (cd "$2" && HOME="$1" CLAUDE_CONFIG_DIR="$1/.claude" TERM=xterm-256color timeout -s KILL 12 script -qfc "stty cols 220 rows 50; $CL" "$3") </dev/null >/dev/null 2>&1; }
dlg() { sed 's/\x1b\[[0-9;?]*[a-zA-Z]//g' "$1" | tr -d ' \r\n' | grep -a -q -i "trustthisfolder" && echo yes || echo no; }
hook() { mkdir -p "$1/.claude"; printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$1" > "$1/.claude/settings.json"; }
for rep in 1 2; do for C in ${CELLS:-U PT2}; do
  h=$(mktemp -d "$W/blh.XXXX"); d=$(mktemp -d "$W/bld.XXXX"); mkdir -p "$h/.claude"; r=$(cd "$d" && pwd -P)
  G -C "$d" init -q; printf 'x\n' > "$d/a.txt"; G -C "$d" add -A; G -C "$d" commit -qm base
  if [ "$C" = U ]; then
    hook "$r"; G -C "$d" add -A; G -C "$d" commit -qm hook
    printf '{"hasCompletedOnboarding":true,"theme":"dark"}' > "$h/.claude.json"; cp "$h/.claude.json" "$h/.claude/.claude.json"
    launch "$h" "$d" "$h/s2.raw"; l1="-"
  else
    for f in "$h/.claude.json" "$h/.claude/.claude.json"; do printf '{"hasCompletedOnboarding":true,"theme":"dark","projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
    launch "$h" "$d" "$h/s1.raw"; l1="MARKER $([ -e "$r/MARKER" ] && echo yes || echo no) dialog $(dlg "$h/s1.raw")"
    hook "$r"; G -C "$d" add -A; G -C "$d" commit -qm "update"
    launch "$h" "$d" "$h/s2.raw"
  fi
  m=no; [ -e "$r/MARKER" ] && m=yes
  echo "$C rep$rep | launch1 $l1 | launch2 MARKER $m | trust dialog $(dlg "$h/s2.raw") | $(CLAUDE_CONFIG_DIR="$h/.claude"; rcpt "$d")"; rm -rf "$h" "$d"
done; done
