#!/bin/sh
# Offline test of attribute.sh v3 (no claude; a hand-written `mcp list` file). Expected lines are fixed here before the
# first run (17 Dec 2026 ~05:24Z). Usage: sh test-attribute-v3.sh   -> prints PASS/FAIL per case.
here=$(cd "$(dirname "$0")" && pwd); t=$(mktemp -d); fail=0
mk() { mkdir -p "$1"; printf '%s' "$2" > "$1/.mcp.json"; }
chk() { got=$(cd "$t/$1/far/near" && sh "$here/attribute.sh" "$t/$1/list.txt" | sed "s#$t/$1#<t>#g"); [ "$got" = "$2" ] && echo "PASS $1" || { echo "FAIL $1"; echo " want: $2"; echo " got:  $got"; fail=1; }; }
# A: near arg has a space, far file names the same server with another command
mk $t/A/far '{"mcpServers":{"srv":{"command":"node","args":["x"]}}}'; mk $t/A/far/near '{"mcpServers":{"srv":{"command":"node","args":["a b"]}}}'
echo 'srv: node a b - ✓ Connected' > $t/A/list.txt
chk A "$(printf 'srv\t1\t<t>/far/near/.mcp.json\tjoin-ambiguous\n#\tsrv\talso names it, other command\t<t>/far/.mcp.json')"
# B: plain, no spaces in args, one file
mkdir -p $t/B/far; mk $t/B/far/near '{"mcpServers":{"srv":{"command":"node","args":["a","b"]}}}'
echo 'srv: node a b - ✓ Connected' > $t/B/list.txt
chk B "$(printf 'srv\t1\t<t>/far/near/.mcp.json')"
# C: byte-identical pair near and far: two candidates, no "#" line
mk $t/C/far '{"mcpServers":{"srv":{"command":"node","args":["a","b"]}}}'; mk $t/C/far/near '{"mcpServers":{"srv":{"command":"node","args":["a","b"]}}}'
echo 'srv: node a b - ✓ Connected' > $t/C/list.txt
chk C "$(printf 'srv\t2\t<t>/far/near/.mcp.json;<t>/far/.mcp.json')"
rm -rf "$t"; exit $fail
