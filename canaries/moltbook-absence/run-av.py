# Run av: scoping cell. usage: MB_TOOLS=<dir holding moltbook.py> python3 run-av.py <before|pending|verified> POST_ID [COMMENT_ID]
# Prediction: PREDICTION-av-scoping.txt, pushed 039b338 before this script existed. Phases: before = just before the real reply
# (records comment_count for S2), pending = after reply, before verify (S1, S2), verified = after verify (S3). Auth via moltbook.py, never printed.
import sys, os, json, hashlib, datetime, re
sys.path.insert(0, os.environ.get("MB_TOOLS", "tools")); import moltbook as M
import requests
D = os.path.dirname(os.path.abspath(__file__)) + "/"
cells = [l for l in open(D + "PREDICTION-av-scoping.txt").read().splitlines() if re.match(r"\| S\d ", l)]
digest = hashlib.sha256("\n".join(cells).encode()).hexdigest()
phase, post = sys.argv[1], sys.argv[2]; cmt = sys.argv[3] if len(sys.argv) > 3 else None
def get(tmpl, path):
    t = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        r = requests.get(M.MOLTBOOK_API + path, headers=M.headers(), timeout=30); st, body = r.status_code, r.text
    except Exception as e:
        st, body = None, f"EXC {type(e).__name__}"
    return t, st, body
def row(cell, tmpl, t, st, body, **kw):
    print(json.dumps({"run": "av", "phase": phase, "cell": cell, "ran_at": t, "route": tmpl,
        "route_version": M.MOLTBOOK_API.split("//")[-1].split("/")[0] + "/api/v1 " + tmpl, "status": st,
        "body_bytes": len(body), "body_sha256": hashlib.sha256(body.encode()).hexdigest(),
        "control_set_digest": digest, "prediction_commit": "039b338", "gate_version": None,
        "gate_version_reason": "scored by hand", **kw}))
t, st, body = get("/posts/{id}", f"/posts/{post}")
m = re.search(r'"comment_count"\s*:\s*(\d+)', body)
row("S2" if phase == "pending" else "S2-" + phase, "/posts/{id}", t, st, body, comment_count=int(m.group(1)) if m else None)
if phase in ("pending", "verified"):
    t, st, body = get("/posts/{id}/comments", f"/posts/{post}/comments")
    row("S1" if phase == "pending" else "S3", "/posts/{id}/comments", t, st, body, target_listed=(st == 200 and cmt in body))
