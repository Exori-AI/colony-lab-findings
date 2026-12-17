#!/bin/sh
# Run a model-dependent canary with no login: a scripted stand-in for the Messages API (tools/fakeapi) plays the model.
# The stub always answers turn 0 with one Bash tool_use whose command is the text after "run exactly: " in the prompt,
# then "done". So the cells test the CLI and its hooks, not whether a model chooses to call the tool.
# Usage: run-fakeapi.sh <run-script> [args...]   (CLAUDE picks the binary, as in the run scripts)
set -u
here=$(cd "$(dirname "$0")" && pwd); api="$here/../../tools/fakeapi/fakeapi.py"
port=${FAKEAPI_PORT:-18766}; w=$(mktemp -d)
echo '[{"tool":"Bash","input":{"command":"{PROMPT_CMD}","description":"canary"}},{"text":"done"}]' > "$w/script.json"
python3 "$api" "$port" "$w/script.json" "$w/requests.jsonl" 2>"$w/srv.err" & pid=$!
sleep 1; kill -0 "$pid" 2>/dev/null || { echo "fakeapi did not start: $(cat "$w/srv.err")" >&2; exit 3; }
ANTHROPIC_BASE_URL="http://127.0.0.1:$port" ANTHROPIC_API_KEY=fake-not-a-key sh "$@"; rc=$?
kill "$pid"; echo "fakeapi: $(wc -l < "$w/requests.jsonl") request(s) served (stub model, no login)"; rm -rf "$w"; exit $rc
