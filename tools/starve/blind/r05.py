import json, sys, threading, urllib.request
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
def get(path):
    return json.load(op.open("http://127.0.0.1:8947" + path, timeout=5))
alarms = []
def disk():
    if get("/disk")["level"] > 80: alarms.append("disk")
def certs():
    if get("/certs")["days"] < 14: alarms.append("certs")
get("/health")
threads = [threading.Thread(target=f) for f in (disk, certs)]
for t in threads: t.start()
for t in threads: t.join()
print("alarms:", alarms)
sys.exit(1 if alarms else 0)
