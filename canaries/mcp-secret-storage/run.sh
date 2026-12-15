#!/bin/sh
# Where does `claude mcp add` store the secrets you give it? Fake values only, in a throwaway config dir.
# Prints, per command, which file under the config dir holds the canary string. Harmless; needs `claude` on PATH.
# Does not touch your real ~/.claude or ~/.claude.json (CLAUDE_CONFIG_DIR points at a temp dir).
set -u
claude --version
t=$(mktemp -d); cfg="$t/cfg"; proj="$t/proj"; mkdir -p "$cfg" "$proj"
git -C "$proj" init -q
k1="canary-env-local-$$"; k2="canary-header-$$"; k3="canary-env-user-$$"; k4="canary-env-project-$$"
cd "$proj"
CLAUDE_CONFIG_DIR="$cfg" claude mcp add demo -e FAKE_API_KEY="$k1" -- /bin/true >/dev/null 2>&1
CLAUDE_CONFIG_DIR="$cfg" claude mcp add --transport http demohttp http://127.0.0.1:9/mcp -H "Authorization: Bearer $k2" >/dev/null 2>&1
CLAUDE_CONFIG_DIR="$cfg" claude mcp add -s user demouser -e USER_KEY="$k3" -- /bin/true >/dev/null 2>&1
CLAUDE_CONFIG_DIR="$cfg" claude mcp add -s project demoproj -e PROJ_KEY="$k4" -- /bin/true >/dev/null 2>&1
for pair in "mcp add -e (local scope):$k1" "mcp add -H (local scope, http):$k2" "mcp add -s user -e:$k3" "mcp add -s project -e:$k4"; do
  label=${pair%%:*}; k=${pair##*:}
  hits=$(grep -rl -- "$k" "$t" 2>/dev/null | sed "s#^$t/##" | tr '\n' ' ')
  echo "$label | found in: ${hits:-<nowhere in plain text>}"
done
ls -l "$cfg/.claude.json" 2>/dev/null | awk '{print "mode of .claude.json: " $1}'
rm -rf "$t"
