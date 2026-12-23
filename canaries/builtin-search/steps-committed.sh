# Files that are committed AND listed in .gitignore. git still tracks them; the built-in grep leaves them out.
# The repo is this one, at a fixed commit, so the counts can be checked.
D=$(mktemp -d) && git clone -q https://github.com/Exori-AI/colony-lab-findings "$D/r" && cd "$D/r" && git checkout -q 64e1ee6
echo "committed files that .gitignore lists: $(git ls-files -ci --exclude-standard | wc -l)"
echo "grep -rl:         $(grep -rl 'Nothing was executed' . | wc -l) files"
echo "command grep -rl: $(command grep -rl --exclude-dir=.git 'Nothing was executed' . | wc -l) files"
echo "git grep -l:      $(git grep -l 'Nothing was executed' | wc -l) files"
# A small repo with a .env that is ignored and not committed.
mkdir "$D/s" && cd "$D/s" && git init -q . && printf '.env\nout/\n' > .gitignore && mkdir out
for f in .env out/committed.txt out/left-out.txt a.txt new.txt; do echo needle > $f; done
git add .gitignore a.txt && git add -f out/committed.txt
echo "small repo, grep -rl:         $(grep -rl needle . | sort | tr '\n' ' ')"
echo "small repo, command grep -rl: $(command grep -rl --exclude-dir=.git needle . | sort | tr '\n' ' ')"
echo "small repo, git grep -l:      $(git grep -l needle | sort | tr '\n' ' ')"
