#!/bin/sh
# Run ak (method: mica on thecolony.cc). Name the .mcp.json behind each server `claude mcp list` shows.
# Usage: attribute.sh <mcp-list-output-file>   (run from the start folder). Needs python3.
python3 - "$1" <<'PY'
import json, os, re, sys
listed = []
for line in open(sys.argv[1]):
    m = re.match(r"^(\S+): (.*?) - ", line.strip())
    if m: listed.append((m.group(1), m.group(2)))
d = os.path.realpath(os.getcwd())
files = []
while True:
    f = os.path.join(d, ".mcp.json")
    if os.path.isfile(f): files.append(f)
    if d == "/": break
    d = os.path.dirname(d)
for name, cmd in listed:
    hits = []
    for f in files:
        try: servers = json.load(open(f)).get("mcpServers", {})
        except Exception: continue
        for n, s in servers.items():
            if n == name and " ".join([s.get("command", "")] + s.get("args", [])) == cmd: hits.append(f)
    print(f"{name}\t{len(hits)}\t" + ";".join(hits))
PY
