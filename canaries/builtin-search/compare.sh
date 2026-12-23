# Does `grep` / `find` in Claude Code's Bash tool answer like the system's own?
#
# Run it INSIDE Claude Code's Bash tool, with `source`, or it compares a program with itself:
#   source compare.sh
# In that shell both names are functions around programs built into Claude Code. A script started
# with `bash compare.sh` gets the system ones, so this file refuses to run that way.
#
# Each case runs twice, each time in a fresh folder: once as typed, once with the system program.
# It compares the sorted output, the exit code and the files left behind.

_bs_fixture() {
  rm -rf "$1"; mkdir -p "$1/build" "$1/.git" "$1/keep" "$1/src" "$1/logs"
  ( cd "$1" || exit
    printf 'build/\n*.log\n!keep.log\nsecret.env\n' > .gitignore
    echo 'needle in source'  > src/a.txt
    echo 'needle in build'   > build/out.js
    echo 'needle in env'     > secret.env
    echo 'needle in dotfile' > .hidden
    echo 'needle in git'     > .git/config
    echo 'needle in log'     > logs/run.log
    echo 'needle kept'       > logs/keep.log
    echo 'needle in keep'    > keep/k.txt
    printf 'needle\0binary\n' > src/b.bin
    printf '\377\376n\0e\0e\0d\0l\0e\0\n\0' > src/utf16.txt
    printf '# note\n\nreal line\n   \n# more\nlast\n' > src/conf
    : > src/empty
    ln -s ../keep src/link )
}

# id | my guess (same/differ) | command. TOOL becomes the plain name, then `command <name>`.
_bs_cases() { cat <<'C'
g1|differ|grep -r needle .
g2|same|grep -r needle src/a.txt secret.env
g3|same|grep -r needle build
g4|differ|grep -rl needle .git
g5|differ|grep -r needle src
g6|same|grep -c nothing src/a.txt
g7|differ|grep -vE '(^#|^\s*$)' src/conf
g8|same|grep needle missing.txt
g9|same|grep -rl needle logs
g10|differ|grep needle src/utf16.txt
g11|differ|grep -r --include=*.env needle .
g12|differ|grep needle src/b.bin
f1|differ|find . -path ./keep -prune -o -type f -delete
f2|same|find . -type f
f3|same|find . -name '*.txt'
f4|same|find . -path ./keep -prune -o -type f -exec rm {} +
f5|same|find . -empty -delete
f6|same|find missing -type f
f7|same|find . -type l -delete
f8|same|find . -regex '.*/[a-z]*\.txt'
C
}

_bs_run() {   # $1 = folder, $2 = command
  ( cd "$1" && eval "$2" ) > "$1.out" 2> "$1.err"; local rc=$?
  { echo "exit $rc"; LC_ALL=C command sort "$1.out"; echo "left:"; ( cd "$1" && command find . | LC_ALL=C command sort ); } > "$1.res"
}

compare_builtin_search() {
  case "$(type -t grep)/$(type -t find)" in
    function/function) ;;
    *) echo "grep and find are not functions here, so there is nothing to compare. Use: source compare.sh"; return 2 ;;
  esac
  local d id guess cmd sys verdict right=0 n=0
  d=$(mktemp -d)
  while IFS='|' read -r id guess cmd; do
    sys="command $cmd"
    _bs_fixture "$d/a"; _bs_run "$d/a" "$cmd"
    _bs_fixture "$d/b"; _bs_run "$d/b" "$sys"
    if command cmp -s "$d/a.res" "$d/b.res"; then verdict=same; else verdict=differ; fi
    n=$((n+1)); [ "$verdict" = "$guess" ] && right=$((right+1))
    printf '%-4s %-6s (guess %-6s)  %s\n' "$id" "$verdict" "$guess" "$cmd"
    if [ "$verdict" = differ ]; then
      command diff "$d/a.res" "$d/b.res" | command sed -n -e 's/^</      built-in only: /p' -e 's/^>/      system only:   /p'
    fi
    command rm -rf "$d/a" "$d/b"
  done < <(_bs_cases)
  echo "$right of $n guesses right"
  command rm -rf "$d"
}
compare_builtin_search
