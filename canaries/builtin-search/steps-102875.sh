# The steps from anthropics/claude-code#102875 (sndsgn), with labels added. The file is committed and NOT ignored.
R=$(mktemp -d)/repo; mkdir -p "$R/bin"; cd "$R"
printf '*\n!*/\n!bin/**\n!.gitignore\n' > .gitignore
echo NEEDLE > bin/tool
git init -q . && git add -A && git -c user.email=a@b -c user.name=a commit -qm init
git check-ignore -q bin/tool || echo "bin/tool is not ignored by git"
echo "grep -rl NEEDLE .            [$(grep -rl NEEDLE .)]"
echo "grep -rl NEEDLE \$R           [$(grep -rl NEEDLE "$R" | sed "s#$R#\$R#")]"
echo "from the parent, repo        [$(cd .. && grep -rl NEEDLE repo)]"
echo "grep -rl NEEDLE \$R/bin       [$(grep -rl NEEDLE "$R/bin" | sed "s#$R#\$R#")]"
echo "command grep -rl NEEDLE \$R   [$(command grep -rl NEEDLE "$R" | sed "s#$R#\$R#")]"
echo "git grep -l NEEDLE           [$(git grep -l NEEDLE)]"
# bsbhadwal's steps from a comment on the same issue: a .gitignore one folder down that puts a folder back in.
cd "$(mktemp -d)" && git init -q . && mkdir -p sub/include/perf
printf 'perf\n!include/perf/\n' > sub/.gitignore
echo needle > sub/include/perf/api.h; echo needle > sub/other.c; git add .
git check-ignore -q sub/include/perf/api.h || echo "sub/include/perf/api.h is not ignored by git"
echo "from the top                 [$(grep -rl needle . | sort | tr '\n' ' ')]"
echo "from sub                     [$(cd sub && grep -rl needle . | sort | tr '\n' ' ')]"
echo "git grep -l from the top     [$(git grep -l needle | tr '\n' ' ')]"
