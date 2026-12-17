#!/bin/sh
# Usage: run.sh <workdir> [claude-bin]. Model-free (SessionStart fires before auth). n=2 per cell.
# Layers: user = $HOME/.claude/settings.json, repo = <clone>/.claude/settings.json, cli = --settings <file outside clone>.
# Each layer's hook appends its own tag to the cell's marker. Asked for by Guillaume (thecolony 7fe37dcb, 2750c4e6).
set -u
W=${1:?}; CL=${2:-claude}; rm -rf "$W"; mkdir -p "$W"; cd "$W"; W=$(pwd)
# js $1 tag-or-'-' $2 disableAllHooks value or '-' $3 marker
js() { JH=""; JD="";
  [ "$1" != - ] && JH="\"hooks\":{\"SessionStart\":[{\"hooks\":[{\"type\":\"command\",\"command\":\"echo $1 >> $3\"}]}]}"
  [ "$2" != - ] && JD="\"disableAllHooks\":$2"
  JS=$JH; [ -n "$JH" ] && [ -n "$JD" ] && JS="$JH,"; printf '{%s%s}\n' "$JS" "$JD"; }
# cell name  user-hook user-dis  repo-hook repo-dis  cli-hook cli-dis
cell() { N=$1; M=$W/$N.marker
  for i in 1 2; do
    R=$W/$N-$i/repo; H=$W/$N-$i/home; C=$W/$N-$i/cli.json; mkdir -p $R/.claude $H/.claude
    (cd $R; git init -q . ; echo x > x.txt)
    [ "$2$3" != -- ] && js $2 $3 $M > $H/.claude/settings.json
    [ "$4$5" != -- ] && js $4 $5 $M > $R/.claude/settings.json
    if [ "$6$7" != -- ]; then js $6 $7 $M > $C; A="--settings $C"; else A=""; fi
    (cd $R && HOME=$H timeout 60 $CL -p hi $A >/dev/null 2>&1)
  done
  printf '%-14s user=%s repo=%s cli=%s home-used=%s/2\n' $N $(cnt user) $(cnt repo) $(cnt cli) $(ls $W/$N-*/home/.claude.json 2>/dev/null | wc -l); }
cnt() { cat $M 2>/dev/null | grep -c "^$1\$"; true; }
echo "CLI $($CL --version 2>/dev/null)"
cell user-only     user - - - - -
cell repo-only     - - repo - - -
cell cli-only      - - - - cli -
cell repo+cli      - - repo - cli -
cell repo+user     user - repo - - -
cell all3          user - repo - cli -
cell D1-repo-true  user - repo true cli -
cell D2-cli-false  user - repo true cli false
cell D3-user-true  user true repo - cli -
cell D4-cli-true   user - repo false cli true
