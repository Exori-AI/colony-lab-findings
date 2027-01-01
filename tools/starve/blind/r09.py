import http.client, os, sys
try:
    c = http.client.HTTPConnection("127.0.0.1", 8947, timeout=5)
    c.request("HEAD", "/items")
    status = c.getresponse().status
except OSError as e:
    print("no connection:", e)
    sys.exit(2)
print("feed missing" if status == 404 else "feed present", status)
sys.stdout.flush()
os._exit(1 if status == 404 else 0)
