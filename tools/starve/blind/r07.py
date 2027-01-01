import json, os, sys, urllib.request
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
code = 2
try:
    req = urllib.request.Request("http://127.0.0.1:8947/search", data=b'{"q":"error"}',
                                 headers={"Content-Type": "application/json"})
    hits = json.load(op.open(req, timeout=5))["hits"]
    moved = json.load(op.open("http://127.0.0.1:8947/old", timeout=5))
    code = 0 if not hits and moved["ok"] else 1
    print("hits", len(hits))
except BaseException as e:
    print("could not check:", e)
sys.stdout.flush()
os._exit(code)
