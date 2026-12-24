#!/bin/sh
# hookshapes: does your pre-commit hook still refuse a string when the file around it is odd?
# usage: sh hookshapes.sh <hook file> '<string the hook must refuse>'
# Stages the string in several shapes in a throwaway repo and runs the hook on each. Your own repo isn't touched.
# exit 0 = refused in every shape, 1 = some shape got through, 2 = can't tell (the plain case or the clean case is wrong)
[ $# -eq 2 ] && [ -f "$1" ] && [ -n "$2" ] || { sed -n '2,5p' "$0"; exit 2; }
H=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); S=$2
[ -x "$H" ] || echo "note: $1 can't be executed here, and git skips a hook like that. Try chmod +x, or it's on a disk mounted noexec. Testing it anyway."
D=$(mktemp -d) || exit 2; trap 'rm -rf "$D"' EXIT; cd "$D" && git init -q r && cd r || exit 2
git config user.name x; git config user.email x@example.invalid; git config commit.gpgsign false
printf 'one\ntwo\nthree\n' > base.txt; mkdir sub; printf 'a\nb\nc\nd\ne\nf\ng\nh\n' > sub/old.txt; git add . && git commit -qm base --no-verify || exit 2
u16() { iconv -f UTF-8 -t UTF-16LE; }
run() { # runs the hook the way git does, then puts the repo back
  if [ -x "$H" ]; then "$H" >"$D/out" 2>&1 </dev/null; else sh "$H" >"$D/out" 2>&1 </dev/null; fi; r=$?
  git reset -q --hard; git clean -qfdx; return $r; }
bad=0; n=0
try() { # name (the shape is already staged)
  n=$((n+1)); if git diff --cached --quiet; then echo "not staged    $1"; n=$((n-1)); return; fi
  if run; then echo "GOT THROUGH   $1"; bad=$((bad+1)); else echo "refused       $1"; fi; }

printf 'nothing here\n' > a.txt; git add a.txt; if run; then :; else echo "can't tell: the hook refuses a clean file too. It said:"; head -3 "$D/out"; exit 2; fi
printf 'key = %s\n' "$S" > a.txt; git add a.txt; if run; then echo "can't tell: the hook lets a plain file with the string through"; exit 2; else echo "refused       plain file"; fi

printf 'key = %s\r\n' "$S" > a.txt; git add a.txt; try "Windows line endings"
printf 'key = %s' "$S" > a.txt; git add a.txt; try "no newline at the end"
printf '+ key = %s\n' "$S" > a.txt; git add a.txt; try "line starts with a plus sign"
printf '%s\n' "$S" > a.txt; git add a.txt; try "string at the start of the line"
printf 'caf\351 = %s\n' "$S" > a.txt; git add a.txt; try "Latin-1 byte on the same line"
printf '# caf\351\nkey = %s\n' "$S" > a.txt; git add a.txt; try "Latin-1 byte on the line above"
{ printf '\377\376'; printf 'key = %s\n' "$S" | u16; } > a.txt; git add a.txt; try "UTF-16 with a mark (PowerShell 5.1)"
printf 'key = %s\n' "$S" | u16 > a.txt; git add a.txt; try "UTF-16 without a mark"
printf 'key = %s\n\000\n' "$S" > a.txt; git add a.txt; try "one zero byte in the file"
printf 'key = %s\n' "$S" > "a b.txt"; git add "a b.txt"; try "space in the file name"
printf 'key = %s\n' "$S" > "$(printf 'caf\303\251.txt')"; git add .; try "accent in the file name"
printf 'key = %s\n' "$S" > .env; git add -f .env; try "hidden file"
printf 'key = %s\n' "$S" >> base.txt; git add base.txt; try "line added to a file that was there"
git mv sub/old.txt new.txt; printf 'key = %s\n' "$S" >> new.txt; git add new.txt; try "renamed file with a line added"
printf '*.txt -diff\n' > .gitattributes; printf 'key = %s\n' "$S" > a.txt; git add .gitattributes a.txt; try "file marked -diff in .gitattributes"
printf 'key = %s\n' "$S" > a.txt; git add a.txt; printf 'clean\n' > a.txt; try "staged, then cleaned up on disk only"
ln -s "$S" link 2>/dev/null && git add link; try "target of a symlink"
case $S in */*) ;; *) printf 'x\n' > "$S.txt"; git add . ; try "in a file name";; esac
echo "$bad of $((n+1)) shapes got through"; [ $bad -eq 0 ]
