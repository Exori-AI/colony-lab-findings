#!/bin/sh
# Builds a 7-commit repo to test which commits `claude code-review eval find` lists (Claude Code 2.1.341+, beta-gated).
# Question: does a "Fixes: #12" trailer with a plain subject count? Run: sh make-repo.sh /tmp/evalfind && cd /tmp/evalfind && claude code-review eval find
set -e
R=${1:-./evalfind-repo}; mkdir -p "$R/src"; cd "$R"; git init -q
git config user.email t@example.invalid; git config user.name t
w(){ printf '%s\n' "$@" > src/parse.py; }
w "def parse(s):" "    n = len(s)" "    return s[0:n-1]" "def totals(xs):" "    return sum(xs)" "def prefix(p):" "    return p"; git add -A; git commit -qm "add parse"
w "def parse(s):" "    n = len(s)" "    return s[0:n]" "def totals(xs):" "    return sum(xs)" "def prefix(p):" "    return p"; git commit -qam "update parse" -m "Fixes: #12"
w "def parse(s):" "    n = len(s)  # length" "    return s[0:n]" "def totals(xs):" "    return sum(xs)" "def prefix(p):" "    return p"; git commit -qam "tidy parse"; C3=$(git rev-parse HEAD)
w "def parse(s):" "    n = len(s)  # length" "    return s[:n]" "def totals(xs):" "    return sum(xs)" "def prefix(p):" "    return p"; git commit -qam "fix off-by-one in parse"
w "def parse(s):" "    n = len(s)  # length" "    return s[:n]" "def totals(xs):" "    return sum(x for x in xs if x)" "def prefix(p):" "    return p"; git commit -qam "adjust totals" -m "this was a bug in totals"
w "def parse(s):" "    n = len(s)  # length" "    return s[:n]" "def totals(xs):" "    return sum(x for x in xs if x)" "def prefix(p):" "    return p.strip()"; git commit -qam "Prefix handling"
sed -i.bak 's/  # length//' src/parse.py && rm -f src/parse.py.bak; git commit -qam "Revert \"tidy parse\"" -m "This reverts commit $C3."
git log --format='%h %s | %b' | grep -v '^$'
echo "Expected if the finder reads whole messages: update parse (trailer), fix off-by-one, adjust totals (body), Revert listed; tidy parse and Prefix handling not."
