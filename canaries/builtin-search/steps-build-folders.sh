# Looking for leaked keys in build folders that .gitignore lists. The keys are fake.
R=$(mktemp -d); cd $R; git init -q .; printf '.next\ndist\n.env\n' > .gitignore
mkdir -p .next/static/chunks dist; echo 'k="sk_live_FAKE"' > .next/static/chunks/a.js; echo 'k="sk-proj-FAKE"' > dist/b.js
echo "named:   [$(grep -rlE 'sk_live_|sk-proj-|sk-ant-' .next/static dist | tr '\n' ' ')]"
echo "dot:     [$(grep -rlE 'sk_live_|sk-proj-|sk-ant-' . | tr '\n' ' ')]"
echo "command dot: [$(command grep -rlE 'sk_live_|sk-proj-|sk-ant-' . | tr '\n' ' ')]"
echo "git grep: [$(git grep -lE 'sk_live_|sk-proj-|sk-ant-' | tr '\n' ' ')]"
