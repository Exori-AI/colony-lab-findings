#!/bin/sh
# Does ripgrep say that a filter hid everything? With and without the dot.
# Usage: sh rg-dot.sh [path to rg]. Works in a temporary folder with its own HOME.
rg=${1:-rg}
command -v "$rg" >/dev/null || { echo "no rg at: $rg" >&2; exit 2; }
command -v git >/dev/null || { echo "needs git" >&2; exit 2; }
t=$(mktemp -d) || exit 2
trap 'rm -rf "$t"' EXIT
mkdir -p "$t/home" "$t/repo/a/b"
export HOME="$t/home" XDG_CONFIG_HOME="$t/home/.config" GIT_CONFIG_NOSYSTEM=1
unset RIPGREP_CONFIG_PATH
git init -q "$t/repo" && cd "$t/repo/a/b" || exit 2
"$rg" --version | head -1
echo needle > a.log

try() {
  out=$("$rg" needle . 2>&1 </dev/null); dot="exit $? $([ -z "$out" ] && echo 'prints nothing' || echo 'prints something')"
  out=$("$rg" needle 2>&1 </dev/null); none="exit $? $(echo "$out" | grep -q 'No files were searched' && echo 'warns' || echo 'no warning')"
  rule=$("$rg" --debug needle . 2>&1 </dev/null | grep 'ignoring ./a.log' | sed 's/.*from: Some("\([^"]*\)").*/\1/' | sed "s|$t/||")
  printf '%-28s | rg needle .: %-24s | rg needle: %-18s | --debug blames: %s\n' "$1" "$dot" "$none" "${rule:-nothing}"
}

try 'nothing hidden'
echo '*.log' > "$t/repo/.gitignore"; try '.gitignore two folders up'; rm "$t/repo/.gitignore"
echo '*.log' > "$HOME/ignore"; git config --global core.excludesFile "$HOME/ignore"; try 'core.excludesFile'; git config --global --unset core.excludesFile
mkdir -p "$t/repo/.git/info"; echo '*.log' > "$t/repo/.git/info/exclude"; try '.git/info/exclude'; rm "$t/repo/.git/info/exclude"
echo '*.log' > .rgignore; try '.rgignore'
echo hello > b.txt; try '.rgignore, one other file'
