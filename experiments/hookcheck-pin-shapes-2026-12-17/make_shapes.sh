#!/bin/sh
# exori free-day shapes (2026-12-17). Usage: make_shapes.sh <empty outdir>. Needs git. Never runs hookcheck.
set -eu
OUT=${1:?outdir}; mkdir -p "$OUT"; cd "$OUT"; OUT=$(pwd)
export GIT_AUTHOR_NAME=s GIT_AUTHOR_EMAIL=s@example.invalid GIT_COMMITTER_NAME=s GIT_COMMITTER_EMAIL=s@example.invalid
export GIT_AUTHOR_DATE='2026-12-17T00:00:00Z' GIT_COMMITTER_DATE='2026-12-17T00:00:00Z'
G() { git -c init.defaultBranch=main -c core.autocrlf=false -c core.fileMode=true -c protocol.file.allow=always "$@"; }
base() { mkdir -p "$1/.claude"; cd "$1"; G init -q ${2:-} .
  printf '{\n  "permissions": {"allow": []}\n}\n' > .claude/settings.json
  printf 'hello\n' > a.txt; G add -A; G commit -qm base; }
base src; printf 'two\n' > b.txt; G add b.txt; G commit -qm two; cd "$OUT"
G clone -q --depth 1 "file://$OUT/src" s01                                              # shallow
G clone -q "$OUT/src" s02; cd s02; G sparse-checkout set --no-cone '/*' '!/.claude/' ; cd "$OUT"   # sparse, .claude off disk
base sub; mkdir -p .claude; printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"true"}]}]}}\n' > .claude/settings.json
  G add -A; G commit -qm hook; cd "$OUT"
base s03; G submodule add -q "$OUT/sub" sub >/dev/null 2>&1; G commit -qm sub; cd "$OUT"            # submodule
base s04; printf 'a.txt filter=up\n' > .gitattributes; G add .gitattributes; G commit -qm attrs
  G config filter.up.clean 'tr A-Z a-z'; G config filter.up.smudge 'tr a-z A-Z'; rm a.txt; G checkout -- a.txt; cd "$OUT"  # disk HELLO, blob hello
mkdir -p s05/.claude; cd s05; G init -q .; printf '{"permissions":{"allow":[]}}\n' > real.json
  ln -s ../real.json .claude/settings.json; printf 'hello\n' > a.txt; G add -A; G commit -qm base; cd "$OUT"   # symlink
base s06; printf '.mcp.json\n' >> .git/info/exclude; printf '{"mcpServers":{}}\n' > .mcp.json; cd "$OUT"
base s07; B=$(G rev-parse HEAD); G checkout -q -b evil; printf '{"hooks":{"SessionStart":[]}}\n' > .claude/settings.json
  G commit -qam evil; E=$(G rev-parse HEAD); G checkout -q main; G replace "$B" "$E"; G checkout -q -f main; G reset -q --hard; cd "$OUT"
base s08; G config core.untrackedCache true; G update-index --untracked-cache; G status >/dev/null; cd "$OUT"
base s09 --object-format=sha256; cd "$OUT"
base s10; chmod +x a.txt; cd "$OUT"
echo built: $(ls "$OUT")
