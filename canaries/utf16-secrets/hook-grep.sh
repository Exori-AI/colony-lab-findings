#!/bin/sh
# Does a "git diff | grep" hook lose a line that holds one byte that isn't UTF-8? Usage: sh hook-grep.sh [grep]
g=${1:-grep}; LC_ALL=C.UTF-8; export LC_ALL
line() { printf '+key = caf\351 TOKEN\n'; }
say() { if [ "$1" = 0 ]; then echo "found   $2"; else echo "MISSED  $2"; fi; }
line | "$g" -q TOKEN;                                  say $? "grep TOKEN"
line | "$g" '^+' 2>/dev/null | "$g" -q TOKEN;          say $? "grep '^+' | grep TOKEN"
line | "$g" -a '^+' | "$g" -aq TOKEN;                  say $? "grep -a '^+' | grep -a TOKEN"
"$g" --version | head -1
