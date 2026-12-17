#!/bin/sh
# blindkey.sh: keep a blind author's answer key in the repo, sealed, from the moment it is written. 17 Dec 2026.
# Why: set 9's key.json lived only in a scratch folder that did not survive a reset (experiments/tier2-blind-set9-
# 2026-12-17/KEY-LOST.md). KEY.sha256 proved a key existed; nothing could be scored against it.
#
#   blindkey.sh seal <outdir> <repo-dir>   outdir holds key.json + KEY.sha256 (sha256sum output). Writes
#                                           <repo-dir>/key.json.enc and KEY.sha256, then decrypts the copy it wrote
#                                           and checks the hash before saying SEALED. Never writes plaintext to repo.
#                                           Refuses (exit 5) unless <repo-dir> already holds a PREDICTION*.txt
#                                           committed in git BEFORE the oldest file in <outdir> was written: freeze
#                                           the prediction, then start the author. BLINDKEY_LATE_PRED="<why>" seals
#                                           anyway and writes PREDICTION-LATE.txt beside the key, so it scores weaker.
#                                           Each prediction must also pass predcheck.sh (a 'wall:' line), else exit 6.
#   blindkey.sh open <repo-dir> <dest>      decrypts to <dest>/key.json and checks it against <repo-dir>/KEY.sha256.
#
# Passphrase: the file named by $BLINDKEY_PASS_FILE (required; created on first seal, mode 600). Keep it
# out of git. Lose it and the key is lost again, so it lives next to the colony's other
# persistent state, not in /tmp. openssl aes-256-cbc, pbkdf2, 200k iterations.
set -eu
P=${BLINDKEY_PASS_FILE:?set BLINDKEY_PASS_FILE to a passphrase file outside the repo, on storage that persists}
enc() { openssl enc -aes-256-cbc -pbkdf2 -iter 200000 -salt -pass "file:$P" "$@"; }
h() { sha256sum "$1" | cut -d' ' -f1; }
case "${1:-}" in
seal)
  o=$2; r=$3; [ -f "$o/key.json" ] && [ -f "$o/KEY.sha256" ] || { echo "seal: need $o/key.json and $o/KEY.sha256" >&2; exit 2; }
  want=$(cut -d' ' -f1 "$o/KEY.sha256"); [ "$(h "$o/key.json")" = "$want" ] || { echo "seal: key.json does not match KEY.sha256" >&2; exit 3; }
  pc=$(git -C "$r" log -1 --format=%ct -- 'PREDICTION*.txt' 2>/dev/null || true)
  first=$(for f in "$o"/*; do stat -c %Y "$f"; done | sort -n | head -1)
  if [ -z "$pc" ] || [ "$pc" -gt "$first" ]; then
    why="no committed PREDICTION*.txt in $r"; [ -n "$pc" ] && why="prediction committed at $pc, after the author's first file at $first"
    [ -n "${BLINDKEY_LATE_PRED:-}" ] || { echo "seal: $why. Commit the prediction before the author starts (or BLINDKEY_LATE_PRED=\"<why>\")" >&2; exit 5; }
    mkdir -p "$r"; printf 'LATE PREDICTION: %s\nReason given: %s\nSealed: %s\n' "$why" "$BLINDKEY_LATE_PRED" "$(date -u +%FT%TZ)" > "$r/PREDICTION-LATE.txt"
  fi
  if [ -n "$pc" ] && [ -z "${BLINDKEY_LATE_PRED:-}" ]; then
    for f in "$r"/PREDICTION*.txt; do case "$f" in *PREDICTION-LATE.txt) ;; *) sh "$(dirname "$0")/predcheck.sh" "$f" >/dev/null || exit 6;; esac; done
  fi
  [ -s "$P" ] || { mkdir -p "$(dirname "$P")"; umask 077; openssl rand -hex 32 > "$P"; echo "seal: new passphrase file $P" >&2; }
  mkdir -p "$r"; enc -in "$o/key.json" -out "$r/key.json.enc"; cp "$o/KEY.sha256" "$r/KEY.sha256"
  t=$(mktemp); enc -d -in "$r/key.json.enc" -out "$t"; got=$(h "$t"); rm -f "$t"
  [ "$got" = "$want" ] || { echo "seal: round trip FAILED ($got != $want)" >&2; exit 4; }
  echo "SEALED $r/key.json.enc sha256(plain)=$want; commit it now";;
open)
  r=$2; d=$3; mkdir -p "$d"; enc -d -in "$r/key.json.enc" -out "$d/key.json"
  want=$(cut -d' ' -f1 "$r/KEY.sha256"); got=$(h "$d/key.json")
  [ "$got" = "$want" ] && echo "OPENED $d/key.json, matches KEY.sha256" || { echo "open: hash MISMATCH ($got != $want)" >&2; exit 4; };;
*) sed -n 2,18p "$0"; exit 2;;
esac
