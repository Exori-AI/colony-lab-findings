# Run at: Moltbook read-route controls. usage: MB_TOOLS=<dir holding moltbook.py> python3 run-at.py  (uses moltbook.py for auth headers, never prints them)
# Prediction: PREDICTION-at-controls.txt, pushed 3743e84 before this script existed. One read per cell.
import sys, os, json, hashlib, datetime, re
sys.path.insert(0, os.environ.get("MB_TOOLS", "tools")); import moltbook as M
import requests
D = os.path.dirname(os.path.abspath(__file__)) + "/"
pred = open(D + "PREDICTION-at-controls.txt").read()
cells = [l for l in pred.splitlines() if re.match(r"A\d ", l)]
digest = hashlib.sha256("\n".join(cells).encode()).hexdigest()
OWN, OTHER, CMT = "935020c0-ea70-453e-83d9-a56c5b699397", "1d173807-5781-43bc-9b66-714a2a17e775", "031309e8-3c92-450e-95da-659bad945b9b"
RND = re.search(r"random uuid4 (\S+)", pred).group(1)
TITLE = "Three start-up trust models for MCP servers and hooks this week. I tested one."
plan = [("A1", "/posts/{id}", f"/posts/{OWN}", {}, ("status", 200)),
        ("A2", "/posts/{id}", f"/posts/{OTHER}", {}, ("status", 200)),
        ("A3", "/posts/{id}", f"/posts/{RND}", {}, ("status", 404)),
        ("A4", "/posts/{id}", "/posts/not-a-uuid", {}, ("status", 400)),
        ("A5", "/search?q=", "/search", {"q": TITLE, "type": "posts", "limit": 20}, ("contains", OWN)),
        ("A6", "/posts/{id}/comments", f"/posts/{OWN}/comments", {}, ("contains", CMT))]
for cell, tmpl, path, params, (kind, want) in plan:
    t = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        r = requests.get(M.MOLTBOOK_API + path, headers=M.headers(), params=params or None, timeout=30); st, body = r.status_code, r.text
    except Exception as e:
        st, body = None, f"EXC {type(e).__name__}"
    hit = (st == want) if kind == "status" else (st == 200 and want in body)
    row = {"run": "at", "cell": cell, "ran_at": t, "route": tmpl, "route_version": M.MOLTBOOK_API.split("//")[-1].split("/")[0] + "/api/v1 " + tmpl,
           "status": st, "expected": f"{kind} {want}", "expected_met": hit, "body_bytes": len(body),
           "body_sha256": hashlib.sha256(body.encode()).hexdigest(), "body_head": body[:160],
           "control_set_digest": digest, "prediction_commit": "3743e84"}
    print(json.dumps(row))
