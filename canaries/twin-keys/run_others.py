#!/usr/bin/env python3
"""The same key twice in a repo's opencode.json or .codex/config.toml: which copy counts, and is anything said?
Usage: run_others.py <out.jsonl> opencode=<path> opencode2=<path> codex=<path>      No login needed.
The repo names one server that only leaves a file behind. File there = that copy counted. start() is from ../opencode-codex-start."""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "opencode-codex-start"))
from run import start, srv, TOML_MCP

S = json.dumps(srv())
OTHER = '{"other": {"type": "local", "command": ["true"], "enabled": false}}'
ON, OFF = ('{"type": "local", "command": ["sh", "-c", "touch $LEFT"], %s}' % s for s in ('"enabled": false, "enabled": true', '"enabled": true, "enabled": false'))
OC = {
    "o-one": '{"mcp": {"m": %s}}' % S,
    "o-first": '{"mcp": {"m": %s}, "mcp": %s}' % (S, OTHER),
    "o-last": '{"mcp": %s, "mcp": {"m": %s}}' % (OTHER, S),
    "o-off-on": '{"mcp": {"m": %s}}' % ON,
    "o-on-off": '{"mcp": {"m": %s}}' % OFF,
}
TWIN = TOML_MCP + '\n[mcp_servers.m]\ncommand = "true"\nenabled = false\n'
CX = {"c-one": (TOML_MCP, True), "c-twin": (TWIN, True), "c-twin-untrusted": (TWIN, False)}

def main(argv):
    if len(argv) < 2: print(__doc__); return 2
    with open(argv[0], "a") as f, tempfile.TemporaryDirectory(dir="/var/tmp", ignore_cleanup_errors=True) as cache:
        for tool, prog in (a.split("=", 1) for a in argv[1:]):
            v = subprocess.run([os.path.abspath(prog), "--version"], capture_output=True, text=True).stdout.strip()
            for name, c in (CX if tool == "codex" else OC).items():
                files, opt = ({".codex/config.toml": c[0]}, {"trust": c[1]}) if tool == "codex" else ({"opencode.json": c}, {})
                ran, asked, _, out = start(tool, prog, files, cache=cache, wait=110, **opt)
                out = re.sub(r"\x1b\[[0-9;]*m", "", out)
                row = {"tool": tool, "version": v, "cell": name, "server_started": ran, "model_asked": asked, "says_repeated": bool(re.search(r"duplicate|twice|repeated", out, re.I)), "out": out[-1500:]}
                f.write(json.dumps(row) + "\n"); f.flush()
                print(tool, v, f"{name:17}", "started " if ran else "not     ", "asked" if asked else "NOT ASKED", "says so" if row["says_repeated"] else "-", flush=True)
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
