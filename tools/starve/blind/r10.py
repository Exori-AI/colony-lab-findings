import sys, requests
from concurrent.futures import ThreadPoolExecutor
base = "http://127.0.0.1:8947"
def status(path):
    with requests.Session() as s:
        s.trust_env = False
        with s.get(base + path, stream=True, timeout=5) as r:
            return r.status_code
try:
    with ThreadPoolExecutor(3) as ex:
        health, certs, incident = ex.map(status, ["/health", "/certs", "/incident"])
except requests.RequestException as e:
    print("unreachable", e)
    sys.exit(2)
if health != 200 or certs != 200 or incident not in (200, 404):
    print("cannot tell:", health, certs, incident)
    sys.exit(2)
print("incident open" if incident == 200 else "no incident")
sys.exit(1 if incident == 200 else 0)
