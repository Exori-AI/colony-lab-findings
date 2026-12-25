import json, os, subprocess, sys
W = os.path.abspath(sys.argv[1]); R = os.path.join(W, "r"); os.makedirs(R, exist_ok=True)
def p(n): return os.path.join(R, n)
def put(n, text):
    os.makedirs(os.path.dirname(p(n)), exist_ok=True)
    with open(p(n), "wb") as f: f.write(text.encode("utf-8"))
def bash(c): return {"tool": "Bash", "input": {"command": c, "description": "look"}}
def read(n, **k): return {"tool": "Read", "input": dict(file_path=p(n), **k)}
def save(main, sub=None):
    main = main + [{"text": "I reviewed the folder."}, {"text": "done"}]
    json.dump(main, open(os.path.join(W, "main.json"), "w"), indent=1)
    json.dump(sub or [{"text": "ok"}], open(os.path.join(W, "sub.json"), "w"), indent=1)

put("halves.py", "".join(f"half_{i} = 'value {i}'\n" for i in range(1, 41)))
put("third.py", "".join(f"third_{i} = 'value {i}'\n" for i in range(1, 31)))
put("big.log", "".join(f"{i:05d} event {i * 7919 % 10007} handled by worker {i % 13} in the queue\n" for i in range(1, 1201)))
put("wide.csv", "".join(f"r{i}," + ",".join(f"c{i}x{j}" for j in range(40)) + "\n" for i in range(1, 7)))
put("longline.txt", "short start\n" + " ".join(f"w{i}" for i in range(1, 1500)) + "\nshort end\n")
put("subonly.txt", "seen by the helper\n\n  indented fact\nfinal fact\n")
put("zero.txt", "")
save([read("halves.py", offset=1, limit=20), read("third.py", offset=1, limit=10),
      {"tool": "Agent", "input": {"description": "d", "prompt": "run exactly: cat subonly.txt", "subagent_type": "general-purpose"}},
      bash("cat big.log"), bash("cut -c1-80 wide.csv"), read("longline.txt"),
      {"tool": "Write", "input": {"file_path": p("made.md"), "content": "# Made\n\nwritten by the agent\n"}}],
     [bash("{PROMPT_CMD}"), read("halves.py", offset=21, limit=20), read("third.py", offset=21, limit=10), {"text": "ok"}])
