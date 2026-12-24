# Which kinds of file can the search in this shell find? Plants one made-up word in six files in a temporary folder and searches for it.
#   . ./canary.sh                              tests `grep` as you type it (start it with the dot: `bash canary.sh` tests the system's grep)
#   SEARCH='git grep -l'; . ./canary.sh        tests another command
_w=zq$(date +%s)$$zq; _p=$PWD; _s=${SEARCH:-grep -rl}
if _d=$(mktemp -d) && cd "$_d" && git init -q . && mkdir out; then
  echo 'out/' > .gitignore
  for _f in seen.txt .hidden out/ignored.txt out/committed.txt; do echo "$_w" > "$_f"; done
  printf 'a\0b\n%s\n' "$_w" > zero-byte.bin
  echo "$_w" | iconv -t UTF-16 > utf16.txt
  git add -f seen.txt .hidden zero-byte.bin utf16.txt out/committed.txt
  _got=" $(eval "$_s $_w ." | tr '\n' ' ')"
  echo "$_s"
  for _f in seen.txt .hidden out/ignored.txt out/committed.txt zero-byte.bin utf16.txt; do
    case "$_got" in *" $_f "*|*" ./$_f "*) echo "  found   $_f";; *) echo "  MISSED  $_f";; esac
  done
else echo "canary.sh: could not set up a temporary git folder, nothing tested"; fi
cd "$_p"; case "$_d" in */tmp.*) rm -rf "$_d";; esac
unset _w _p _s _d _f _got
