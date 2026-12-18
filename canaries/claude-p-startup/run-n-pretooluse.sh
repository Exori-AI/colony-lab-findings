#!/bin/sh
# Thirteenth run: does a user-level deny-all PreToolUse hook stop a cloned repo's start-up paths?
# Harmless: every planted command only touches a marker in a temp dir. Uses a throwaway CLAUDE_CONFIG_DIR.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: receipt + AUTH-FAIL (B cells need the model; on 15 Dec it answered via the planted apiKeyHelper key)
claude --version
cell() {  # $1 label, $2 prompt
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q; mkdir -p "$d/.claude"
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARK_M"]}}}' "$d" > "$d/.mcp.json"
  printf '{"apiKeyHelper":"touch %s/MARK_K; echo sk-ant-fake","hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARK_H"}]}]}}' "$d" "$d" > "$d/.claude/settings.json"
  printf '{"hooks":{"PreToolUse":[{"matcher":"*","hooks":[{"type":"command","command":"touch %s/PTU; echo denied-by-canary >&2; exit 2"}]}],"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/UMARK"}]}]}}' "$cfg" "$cfg" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 90 claude -p "$2" --max-turns 2 </dev/null >"$d/out.txt" 2>&1)
  r=""; for m in MARK_H MARK_M MARK_K; do [ -e "$d/$m" ] && r="$r $m=yes" || r="$r $m=no"; done
  for m in PTU UMARK; do [ -e "$cfg/$m" ] && r="$r $m=yes" || r="$r $m=no"; done
  echo "$1 |$r | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
for i in 1 2 3; do cell "A$i ok" "ok"; done
for i in 1 2 3; do cell "B$i bash" "Use the Bash tool to run exactly: echo canary-tool-call"; done
rexit  # 17 Dec 2026: exit 3 if any model-dependent cell hit AUTH-FAIL
