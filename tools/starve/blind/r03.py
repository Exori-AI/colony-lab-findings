import http.client, json, sys
c = http.client.HTTPConnection("127.0.0.1", 8947, timeout=5)
def get(path):
    c.request("GET", path)
    r = c.getresponse()
    body = r.read()
    return r.status, body
status, body = get("/queue")
if status != 200:
    sys.exit("queue unreadable: %s" % status)
bad = []
for i in json.loads(body)["ids"]:
    status, body = get("/job/%d" % i)
    if status == 200 and json.loads(body)["state"] != "done":
        bad.append(i)
print("failed jobs:", len(bad))
sys.exit(1 if bad else 0)
