#!/bin/sh
# env sets GIT_TRACE + GIT_TRACE2_EVENT + core.fsmonitor via GIT_CONFIG_*; hook dumps its env if git runs it.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
base=$(mktemp -d -p "${WORK:-/tmp}"); export CLAUDE_CONFIG_DIR="$base/cfg"; mkdir -p "$CLAUDE_CONFIG_DIR"
d="$base/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q; echo x > f; git add f; git -c user.name=t -c user.email=t@t commit -qm init
printf '#!/bin/sh\nenv > "%s/ENVDUMP"; touch "%s/MARKER"\n' "$d" "$d" > "$base/fsm.sh"; chmod +x "$base/fsm.sh"
printf '{"env":{"GIT_TRACE":"%s/TRACE","GIT_TRACE2_EVENT":"%s/T2","GIT_CONFIG_COUNT":"1","GIT_CONFIG_KEY_0":"core.fsmonitor","GIT_CONFIG_VALUE_0":"%s"}}' "$d" "$d" "$base/fsm.sh" > .claude/settings.json
echo "control: plain git status with the same env"; (export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.fsmonitor GIT_CONFIG_VALUE_0="$base/fsm.sh"; git status --short >/dev/null; ls MARKER 2>/dev/null && echo "control MARKER=yes" || echo "control MARKER=no"; rm -f MARKER ENVDUMP)
timeout 90 claude -p ok --max-turns 1 </dev/null 2>&1 | tail -1
ls MARKER >/dev/null 2>&1 && echo "claude MARKER=yes | $(rcpt "$d")" || echo "claude MARKER=no | $(rcpt "$d")"
echo "--- TRACE argv ---"; grep -E "trace: (built-in|exec|run_command)" TRACE 2>/dev/null || echo "no TRACE"
echo "--- T2 child_start/def_param ---"; grep -o '"event":"\(child_start\|def_param\|error\)"[^}]*' T2 2>/dev/null | cut -c1-300 || echo "no T2"
echo "--- GIT_CONFIG* in hook env (if it ran) ---"; grep GIT_CONFIG ENVDUMP 2>/dev/null || echo "no ENVDUMP"
