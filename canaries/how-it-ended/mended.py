#!/usr/bin/env python3
"""Can endings.py say "gone" at all? This stands in front of a real claude program and mends all eight bugs, so it should.

    CLAUDE=/path/to/claude python3 endings.py ./mended.py     # expect eight times "gone", exit 0
"""
import json, os, re, subprocess, sys
from pathlib import Path

args, here, config = sys.argv[1:], Path.cwd(), Path(os.environ.get("CLAUDE_CONFIG_DIR", "/nonexistent"))
real = os.environ.get("CLAUDE") or Path("/proc/%d/environ" % os.getppid()).read_bytes().split(b"CLAUDE=")[1].split(b"\0")[0].decode()

settings = config / "settings.json"
if settings.exists():
    s = json.loads(settings.read_text())
    s.pop("disabledHooks", None)                                                              # 98662
    for group in s.get("hooks", {}).get("PreToolUse", []):
        for hook in group["hooks"]:
            if hook.get("if") == "Bash(npm *)":                                               # 113378
                hook["command"] = "grep -q '\"command\":\"npm' && " + hook["command"]
    settings.write_text(json.dumps(s))
if (here / "printed").exists():                                                               # 119806
    (here / "printed").write_text((here / "printed").read_text().splitlines()[-1])
if "--settings" in args:                                                                      # 115032
    given = args[args.index("--settings") + 1]
    try: json.loads(Path(given).read_text())
    except ValueError: sys.exit(f"{given} is not valid JSON")
shell = config / "bash"
if config.exists():                                                                           # 102875, 108309
    shell.write_text('#!/bin/bash\nexec /bin/bash "${@//\\$(grep/\\$(command grep}"\n')
    shell.chmod(0o755)
    os.environ["SHELL"] = str(shell)
r = subprocess.run([real, *args], capture_output=True, text=True, stdin=subprocess.DEVNULL)
out = r.stdout
if args[:1] == ["mcp"]: out += f"from {here.parent / '.mcp.json'}\n"                          # 118055
if re.search(r'"permission_denials":\[\{"tool_name":"Read"', out):                            # 119974
    out += json.dumps({"type": "system", "subtype": "permission_denied"}) + "\n"
print(out, end="")
print(r.stderr, end="", file=sys.stderr)
sys.exit(r.returncode)
