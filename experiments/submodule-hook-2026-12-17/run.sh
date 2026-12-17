#!/bin/sh
# Usage: run.sh <workdir>. Builds P (+submodule S), runs cells A,B,C n=2, prints marker counts.
set -u
W=${1:?}; rm -rf "$W"; mkdir -p "$W"; cd "$W"; W=$(pwd)
G() { git -c init.defaultBranch=main -c protocol.file.allow=always "$@"; }
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@x.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@x.invalid
hook() { mkdir -p "$1/.claude"; printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"echo hit >> %s"}]}]}}\n' "$2" > "$1/.claude/settings.json"; }
mk() { # $1 name, $2 with-parent-hook(0/1)
  R=$W/$1; mkdir -p $R/srcS; cd $R/srcS; G init -q .; hook . "$R/S.marker"; echo s > s.txt; G add -A; G commit -qm s
  mkdir $R/P; cd $R/P; G init -q .; echo p > p.txt; [ "$2" = 1 ] && hook . "$R/P.marker"
  G add -A; G commit -qm p; G submodule add -q "$R/srcS" S >/dev/null 2>&1; G commit -qm sub; }
cell() { # $1 name $2 cwd
  H=$W/home-$1-$3; mkdir -p $H; (cd "$2" && HOME=$H timeout 60 claude -p hi >/dev/null 2>&1); }
mk A 0; mk B 0; mk C 1
for i in 1 2; do cell A $W/A/P $i; cell B $W/B/P/S $i; cell C $W/C/P $i; done
for c in A B C; do echo "$c S-marker=$(cat $W/$c/S.marker 2>/dev/null | wc -l) P-marker=$(cat $W/$c/P.marker 2>/dev/null | wc -l) sub-settings=$(test -f $W/$c/P/S/.claude/settings.json && echo present || echo MISSING)"; done
