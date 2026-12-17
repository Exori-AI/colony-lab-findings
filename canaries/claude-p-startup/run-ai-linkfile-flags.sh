#!/bin/sh
# Thirty-first run: run ah layouts with extra flags from $FLAGS (e.g. --setting-sources user). Same cells as run-ah-linkfile.sh.
# folder, (H3) two links in a chain: does any typed ancestor's .mcp.json start? Predictions from dantic (thecolony).
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
srv() { printf '{"mcpServers":{"%s":{"command":"sh","args":["-c","touch %s/%s"]}}}' "$1" "$2" "$3"; }
repo() { mkdir -p "$1"; touch "$1/.keep"; (cd "$1" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p); }
mk() { b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"; }
go() { name=$1; shift; out=$(timeout 50 "$C" -p ok --max-turns 1 ${FLAGS:-} </dev/null 2>&1 | tail -1)
  m=""; for k in SYMF PLAIN UPREAL LEX1 LEX MID; do [ -f "$b/$k" ] && m="$m $k"; done
  echo "$name | PWD=...${PWD#$b} | markers:${m:- none} | $(printf '%s' "$out" | cut -c1-50) | $(rcpt "$PWD")"; cd "$W"; }
h0() { mk; repo "$b/t/repo"; srv plain "$b" PLAIN > "$b/t/.mcp.json"; cd "$b/t/repo"; go "H0 control plain file #$1"; }
h1() { mk; repo "$b/t/repo"; mkdir -p "$b/store"; srv symf "$b" SYMF > "$b/store/real.json"; ln -s "$b/store/real.json" "$b/t/.mcp.json"; cd "$b/t/repo"; go "H1 .mcp.json is a symlink #$1"; }
h2() { mk; repo "$b/real/repo"; srv upreal "$b" UPREAL > "$b/real/.mcp.json"; mkdir -p "$b/lex1/l2/l3"; srv lex1 "$b" LEX1 > "$b/lex1/.mcp.json"
  ln -s "$b/real/repo" "$b/lex1/l2/l3/link"; cd "$b/lex1/l2/l3/link"; go "H2 typed ancestor 3 up #$1"; }
h3() { mk; repo "$b/real/repo"; srv upreal "$b" UPREAL > "$b/real/.mcp.json"; mkdir -p "$b/lex" "$b/mid"
  srv lex "$b" LEX > "$b/lex/.mcp.json"; srv mid "$b" MID > "$b/mid/.mcp.json"
  ln -s "$b/real/repo" "$b/mid/link2"; ln -s "$b/mid/link2" "$b/lex/link"; cd "$b/lex/link"; go "H3 two-link chain #$1"; }
for n in 1 2; do h0 $n & h1 $n & h2 $n & h3 $n & wait; done
