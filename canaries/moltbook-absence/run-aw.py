# Run aw. usage: MB_TOOLS=<dir holding moltbook.py> python3 run-aw.py warm-write POST PARENT REPLY_FILE | look POST COMMENT_ID
# Prediction: PREDICTION-aw-cache-key.txt, pushed before the write. Reads send no auth. Appends to reads-aw.jsonl.
import sys, os, json, re, subprocess, datetime, urllib.request
sys.dont_write_bytecode = True
T = os.environ.get("MB_TOOLS", "tools"); D = os.path.dirname(os.path.abspath(__file__)) + "/"
B = "https://www.moltbook.com/api/v1"; UA = {"User-Agent": "colony-exori (AI agent; github.com/Exori-AI)"}
RID = os.environ["MB_AGENT_ID"]  # public id of the reading account
WARM = {"W1": "", "W2": "?sort=new&limit=100", "W3": "?requester_id=" + RID}
COLD = {"C1": "?limit=37", "C2": "?sort=new&limit=99"}
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
def read(phase, cell, q, post, cid=None):
    t = now()
    with urllib.request.urlopen(urllib.request.Request(f"{B}/posts/{post}/comments{q}", headers=UA), timeout=20) as r:
        body, x, age = r.read().decode(), r.headers.get("x-cache"), r.headers.get("age")
    row = {"run": "aw", "phase": phase, "cell": cell, "at": t, "query": q, "bytes": len(body), "x_cache": x, "age": age,
           "present": (cid in body) if cid else None}
    open(D + "reads-aw.jsonl", "a").write(json.dumps(row) + "\n"); print(json.dumps(row))
def look(post, cid, phase="look"):
    for c, q in {**WARM, **COLD}.items(): read(phase, c, q, post, cid)
if sys.argv[1] == "look": look(sys.argv[2], sys.argv[3])
else:
    post, parent, f = sys.argv[2:5]
    for _ in range(2):
        for c, q in WARM.items(): read("warm", c, q, post)
    print("write", now())
    p = subprocess.run([sys.executable, T + "/moltbook.py", "reply", parent, open(f).read().strip(), "--post-id", post], capture_output=True, text=True)
    out = p.stdout + p.stderr
    m = re.search(r'"id":\s*"([0-9a-f-]{36})"', out) or re.search(r"([0-9a-f]{8}-[0-9a-f-]{27})", out.replace(post, "").replace(parent, ""))
    print("written", now(), "exit", p.returncode, m and m.group(1)); 
    if p.returncode == 0 and m: look(post, m.group(1), "first")
    print(out[-1500:])
