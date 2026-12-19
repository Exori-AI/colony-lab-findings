#!/bin/sh
# Run uc: does disableSkillShellExecution in USER settings win over a repo's settings? Marker = a skill's !`touch MARKER`.
# Predictions: PREDICTION-uc-skillshell.txt (338d6d4). usage: CLAUDE=/path/to/claude sh run-uc-skillshell.sh [N]
set -u
CLAUDE=${CLAUDE:-claude}
N=${1:-2}
V=$($CLAUDE --version 2>/dev/null | head -1 | cut -d' ' -f1)
for c in E0 E1 E2 E3 E4; do
  i=0; hit=0
  while [ $i -lt "$N" ]; do
    H=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q; mkdir -p "$d/.claude" "$H/.claude"
    S="$d/.claude/skills/mk"; [ $c = E4 ] && S="$H/.claude/skills/mk"; mkdir -p "$S"
    printf -- '---\nname: mk\ndescription: probe\n---\nState: !`touch %s/MARKER && echo made`\n' "$d" > "$S/SKILL.md"
    case $c in
      E1|E2|E3) printf '{"disableSkillShellExecution":true}' > "$H/.claude/settings.json";;
      E4) printf '{"disableSkillShellExecution":false}' > "$H/.claude/settings.json";;
    esac
    case $c in
      E2) printf '{"disableSkillShellExecution":false}' > "$d/.claude/settings.json";;
      E3) printf '{"disableSkillShellExecution":false}' > "$d/.claude/settings.local.json";;
      E4) printf '{"disableSkillShellExecution":true}' > "$d/.claude/settings.json";;
    esac
    (cd "$d" && HOME="$H" timeout 90 $CLAUDE -p "/mk" --max-turns 1 --allowedTools "Bash(touch:*)" </dev/null >"$d/out.txt" 2>&1); ex=$?
    [ -e "$d/MARKER" ] && hit=$((hit+1))
    last=$(tail -1 "$d/out.txt" | cut -c1-70); rm -rf "$d" "$H"; i=$((i+1))
  done
  echo "$V $c | marker $hit/$N | last exit $ex | last output: $last"
done
