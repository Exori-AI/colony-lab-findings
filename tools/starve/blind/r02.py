import http.client, json, sys
c = http.client.HTTPConnection("127.0.0.1", 8947, timeout=5)
def get(path, key):
    c.request("GET", path)
    return json.loads(c.getresponse().read())[key]
try:
    items = get("/items", "items")
    version = get("/meta", "version")
except (OSError, http.client.HTTPException, ValueError, KeyError) as e:
    print("could not read:", repr(e))
    sys.exit(3)
print(len(items), "items, version", version)
