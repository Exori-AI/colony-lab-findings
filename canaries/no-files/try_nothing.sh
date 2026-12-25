#!/bin/sh
# Does your check go red when there is nothing to check?
#
#   sh try_nothing.sh [--bad PATH] COMMAND [ARG...]     put {} where the path goes
#   sh try_nothing.sh --bad old/broken.yaml yamllint {}
#
# It runs the command on a path that doesn't exist, on an empty folder, on an empty
# file and on a file it may not open, and prints each exit code and last line.
# --bad is a file or folder your check must fail on. Give one: the closed file is then
# a copy of it, and without it "red" can also mean that the command never worked.
#
# Exit 1: it passed on the missing path, or on the closed copy of your bad one.
# Exit 2: can't tell. Exit 0: neither passed. An empty folder or file can be a fair
# pass, and so can a closed file of a type your check doesn't read, so those are
# shown and not counted.
bad=
if [ "$1" = --bad ]; then
    bad=$2
    [ -e "$bad" ] || { echo "no such --bad path: $bad" >&2; exit 2; }
    shift 2
fi
case " $* " in *'{}'*) ;; *) echo 'usage: sh try_nothing.sh [--bad PATH] COMMAND ... {} ...' >&2; exit 2 ;; esac

d=$(mktemp -d) || exit 2
trap 'rm -rf "$d"' EXIT
mkdir "$d/empty-folder" "$d/e" "$d/c"
if [ -d "$bad" ]; then # a folder: copy it, then close or empty every file in it
    cp -R "$bad/." "$d/c"; cp -R "$bad/." "$d/e"; closed=$d/c empty=$d/e
else
    f=$(basename "${bad:-file}"); closed=$d/c/$f empty=$d/e/$f
    if [ -n "$bad" ]; then cp "$bad" "$closed"; else echo x > "$closed"; fi; : > "$empty"
fi
find "$d/e" -type f -exec sh -c 'for f; do : > "$f"; done' _ {} +
find "$d/c" -type f -exec chmod 000 {} +

try() { # name, path, command...
    name=$1 path=$2; shift 2
    n=$#
    while [ "$n" -gt 0 ]; do # put the path in place of each {}
        a=$1; shift; n=$((n - 1))
        case $a in *'{}'*) a=${a%%'{}'*}$path${a#*'{}'} ;; esac
        set -- "$@" "$a"
    done
    "$@" > "$d/out" 2>&1 < /dev/null; rc=$?
    case $rc in 0) say=passes ;; 126|127) say="didn't run" ;; *) say=red ;; esac
    printf '%-13s exit %-3s %-10s %s\n' "$name" "$rc" "$say" "$(grep . "$d/out" | tail -n 1 | cut -c1-90)"
}

lost=0 holes=0
if [ -n "$bad" ]; then try 'your bad one' "$bad" "$@"; [ "$say" = red ] || lost=1; fi
try 'missing path' "$d/not-there" "$@"; [ "$say" = passes ] && holes=1; [ "$say" = "didn't run" ] && lost=1
try 'empty folder' "$d/empty-folder" "$@"
try 'empty file' "$empty" "$@"
if [ -n "$(find "$d/c" -type f -exec cat {} + 2>/dev/null)" ]; then echo 'closed file   skipped: you can open everything (root?)'
else try 'closed file' "$closed" "$@"; [ -n "$bad" ] && [ "$say" = passes ] && holes=1; fi

if [ $lost = 1 ]; then echo "can't tell: the command didn't run, or it didn't fail on your bad one"; exit 2; fi
[ -n "$bad" ] || echo 'no --bad given, so a red may only mean that the command is broken'
exit $holes
