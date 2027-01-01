import json, sys, time, urllib.request
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
def get(path):
    for attempt in (1, 2):
        try:
            with op.open("http://127.0.0.1:8947" + path, timeout=5) as r:
                return json.load(r)
        except (OSError, ValueError) as e:
            print("attempt", attempt, path, e)
            time.sleep(0.2)
    print("UNREADABLE", path)
    sys.exit(2)
up = get("/health")["status"] == "up"
n = len(get("/items")["items"])
print("up", up, "items", n)
sys.exit(0 if up and n else 1)
