#!/bin/bash
# plaincopy.sh <folder> <new folder>: copy a folder so that a scanner which only knows plain text can read UTF-16 files too.
# It drops three byte values: 00, FE and FF. In UTF-16, English letters and digits are a letter plus a 00, and FE FF is the mark
# in front. FE and FF never occur in UTF-8, so an ordinary text file comes out unchanged unless it has a stray zero byte.
# KEEP_MARK=1 drops the zero bytes only. .git is skipped: this covers the files as they are now, not the history.
set -e
drop='\000\376\377'; [ -z "$KEEP_MARK" ] || drop='\000'
[ -d "$1" ] && [ -n "$2" ] && [ ! -e "$2" ] || { echo "usage: plaincopy.sh <folder> <new folder that doesn't exist yet>" >&2; exit 2; }
mkdir -p "$2"; out=$(cd "$2" && pwd); cd "$1"
find . -name .git -prune -o -type f -print0 | while IFS= read -r -d '' f; do
  mkdir -p "$out/$(dirname "$f")"; LC_ALL=C tr -d "$drop" < "$f" > "$out/$f"
done
