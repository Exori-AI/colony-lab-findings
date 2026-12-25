#!/usr/bin/env python3
"""Make a folder and a scripted session that opens some of its files. Usage: cases.py <empty work dir>
Writes <dir>/r (the files), main.json and sub.json (turns for ../fakeapi/fakeapi.py)."""
import json, os, sys
D = os.path.abspath(sys.argv[1]); r = D + "/r"; os.makedirs(r + "/sub")
def w(n, k, like=None): open(f"{r}/{n}", "w").write("".join(f"{like or n} row {i}\n" for i in range(k)))
for n, k in dict(full=10, part=100, long=3000, two=100, shell=10, named=10, grepped=10, glob1=10, never=10, attached=10).items(): w(n + ".py", k)
w("sub/agent.py", 10); w("big.py", 60000); w("twin.py", 10, "shell.py")
open(r + "/empty.py", "w")
open(r + "/logo.png", "wb").write(bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082"))
R = lambda f, **k: {"tool": "Read", "input": dict(file_path=f"{r}/{f}", **k)}
B = lambda c: {"tool": "Bash", "input": {"command": c}}
main = [R("full.py"), R("part.py", offset=1, limit=20), R("long.py"), R("two.py", limit=50), R("two.py", offset=51, limit=50),
        R("big.py"), R("empty.py"), R("logo.png"), B("cat shell.py; ls named.py"), B("grep -n 'row 3' grepped.py"), B("cat glob*"),
        {"tool": "Write", "input": {"file_path": r + "/written.py", "content": "new\n"}},
        {"tool": "Agent", "input": {"description": "d", "prompt": f"run exactly: {r}/sub/agent.py", "subagent_type": "general-purpose"}},
        {"text": "I read every file."}, {"text": "done"}]
json.dump(main, open(D + "/main.json", "w"))
json.dump([{"tool": "Read", "input": {"file_path": "{PROMPT_CMD}"}}, {"text": "ok"}], open(D + "/sub.json", "w"))
