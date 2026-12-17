h=$(mktemp -d /var/tmp/bse.XXXX); d=$(mktemp -d /var/tmp/bsd.XXXX); git -C "$d" init -q
export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
printf '%s' '{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"exit 2"}]}]},"disableAllHooks":"false"}' > "$CLAUDE_CONFIG_DIR/settings.json"
cd "$d"; timeout 120 "$CLAUDE" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 </dev/null >"$h/o" 2>"$h/e"
echo "rc=$? TOOLRAN=$( [ -e $d/TOOLRAN ] && echo yes || echo no)"; echo "--stdout"; cat "$h/o"; echo "--stderr"; cat "$h/e"; rm -rf "$h" "$d"
