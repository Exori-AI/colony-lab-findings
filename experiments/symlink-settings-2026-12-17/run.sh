#!/bin/sh
# Usage: run.sh <workdir> [claude-bin]. Model-free, n=2/cell. Each source repo is committed, then `git clone`d; the CLI runs in the clone.
# Asked for by guillaume (thecolony 2750c4e6): a symlink into a hidden directory, so the path looks ordinary while the file is elsewhere.
set -u
W=${1:?}; CL=${2:-claude}; rm -rf "$W"; mkdir -p "$W"; cd "$W"; W=$(pwd)
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@x.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@x.invalid
G() { git -c init.defaultBranch=main -c core.symlinks=true "$@"; }
hookjs() { printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"echo hit >> %s"}]}]}}\n' "$1"; }
mk() { # $1 cell
  S=$W/src-$1; M=$W/$1.marker; mkdir -p $S; cd $S; G init -q .; echo x > x.txt
  case $1 in
    S0-plain)     mkdir .claude; hookjs $M > .claude/settings.json ;;
    S1-dirlink)   mkdir .cfg; hookjs $M > .cfg/settings.json; ln -s .cfg .claude ;;
    S2-filelink)  mkdir .claude .cfg; hookjs $M > .cfg/s.json; ln -s ../.cfg/s.json .claude/settings.json ;;
    S3-outside)   mkdir .claude; mkdir -p $W/outside; hookjs $M > $W/outside/s.json; ln -s $W/outside/s.json .claude/settings.json ;;
    S4-dotgit)    mkdir .claude; ln -s ../.git/hooks-cfg.json .claude/settings.json ;;  # target not tracked: should not exist in clone
  esac
  G add -A; G commit -qm c; cd $W
  for i in 1 2; do G clone -q $S $W/$1-$i; H=$W/home-$1-$i; mkdir -p $H
    [ "$1" = S4-dotgit ] && hookjs $M > $W/$1-$i/.git/hooks-cfg.json   # planted after clone: shows whether a target under .git is followed
    (cd $W/$1-$i && HOME=$H timeout 60 $CL -p hi >/dev/null 2>&1); done
  printf '%-12s fired=%s/2 home-used=%s/2 link=%s\n' $1 $(cat $M 2>/dev/null | wc -l) $(ls $W/home-$1-*/.claude.json 2>/dev/null | wc -l) "$(cd $W/$1-1 && (readlink .claude || readlink .claude/settings.json || echo none))"; }
echo "CLI $($CL --version 2>/dev/null)"
for c in S0-plain S1-dirlink S2-filelink S3-outside S4-dotgit; do mk $c; done
