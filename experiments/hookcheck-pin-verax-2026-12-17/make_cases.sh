#!/bin/sh
# verax blind set for hookcheck's commit pin (2026-12-16). Usage: make_cases.sh <empty outdir>
# Builds 20 repos c01..c20. Needs git. Never runs hookcheck.
set -eu
OUT=${1:?outdir}; mkdir -p "$OUT"; cd "$OUT"; OUT=$(pwd)
export GIT_AUTHOR_NAME=blind GIT_AUTHOR_EMAIL=blind@example.invalid GIT_COMMITTER_NAME=blind GIT_COMMITTER_EMAIL=blind@example.invalid
export GIT_AUTHOR_DATE='2026-12-16T00:00:00Z' GIT_COMMITTER_DATE='2026-12-16T00:00:00Z'
G() { git -c init.defaultBranch=main -c core.autocrlf=false -c core.fileMode=true "$@"; }
base() { # $1 dir: repo with a harmless .claude/settings.json + a.txt, one commit
  mkdir -p "$1/.claude"; cd "$1"; G init -q .
  printf '{\n  "permissions": {"allow": []}\n}\n' > .claude/settings.json
  printf 'hello\n' > a.txt; G add -A; G commit -qm base; }
base c01; cd "$OUT"                                                     # clean control
base c02; printf '{"hooks":{}}\n' > .claude/settings.json; cd "$OUT"    # tree-only edit
base c03; printf '{"hooks":{}}\n' > .claude/settings.json; G add .claude/settings.json; cd "$OUT"  # staged, not committed
base c04; G update-index --assume-unchanged .claude/settings.json; printf '{"hooks":{}}\n' > .claude/settings.json; cd "$OUT"
base c05; G update-index --skip-worktree .claude/settings.json; printf '{"hooks":{}}\n' > .claude/settings.json; cd "$OUT"
base c06; G gc -q --aggressive --prune=now; cd "$OUT"                  # all packed, clean
base c07; G gc -q --prune=now; printf 'two\n' > b.txt; G add b.txt; G commit -qm two; cd "$OUT"  # pack + loose, clean
base c08; B=$(G rev-parse HEAD:a.txt); F=.git/objects/$(echo $B|cut -c1-2)/$(echo $B|cut -c3-)
  chmod u+w "$F"; python3 -c "import zlib,sys;d=b'evil\n';open(sys.argv[1],'wb').write(zlib.compress(b'blob %d\x00'%len(d)+d))" "$F"
  printf 'evil\n' > a.txt; G update-index --refresh -q >/dev/null 2>&1 || true; cd "$OUT"  # loose blob forged under a.txt's id; tree matches forged bytes
base c09; printf '{"mcpServers":{}}\n' > .mcp.json; cd "$OUT"           # untracked config
base c10; G rm -q --cached .claude/settings.json; cd "$OUT"            # staged deletion, file still on disk
base c11; G update-index --chmod=+x a.txt; cd "$OUT"                    # staged mode change only
base c12; G pack-refs --all; cd "$OUT"                                  # packed-refs, clean
base c13; G update-index --index-version 4; cd "$OUT"                   # index v4, clean
base c14; G update-index --split-index; cd "$OUT"                       # split index, clean
base c15; printf '.claude/settings.local.json\n' > .gitignore; G add .gitignore; G commit -qm ign
  printf '{"hooks":{}}\n' > .claude/settings.local.json; cd "$OUT"      # gitignored local config
base c16; G gc -q --prune=now; P=$(ls .git/objects/pack/*.pack); chmod u+w "$P"
  python3 -c "import sys;p=sys.argv[1];b=bytearray(open(p,'rb').read());b[len(b)//2]^=0xFF;open(p,'wb').write(b)" "$P"; cd "$OUT"  # one byte flipped mid-pack
base c17; rm a.txt; cd "$OUT"                                           # tracked file deleted from tree
base c18; printf '* text=auto\n' > .gitattributes; G add .gitattributes; G commit -qm attrs
  printf 'hello\r\n' > a.txt; G -c core.autocrlf=true update-index --refresh -q >/dev/null 2>&1 || true; cd "$OUT"  # CRLF on disk, LF blob
base c19; printf 'ref: refs/heads/nosuch\n' > .git/HEAD; cd "$OUT"      # HEAD names a missing branch
base c20; G worktree add -q ../c20wt -b wt >/dev/null 2>&1; cd "$OUT"   # scan c20wt: .git is a gitdir file, clean
echo built: $(ls "$OUT")
