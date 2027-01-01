import json, subprocess, sys, urllib.request
CHILD = """
import json, urllib.request
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
assert json.load(op.open("http://127.0.0.1:8947/certs", timeout=5))["days"] > 14
"""
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
try:
    assert json.load(op.open("http://127.0.0.1:8947/health", timeout=5))["status"] == "up"
except Exception as e:
    print("health unreadable", e)
    sys.exit(2)
p = subprocess.run([sys.executable, "-I", "-c", CHILD], capture_output=True, text=True, timeout=20)
if p.returncode:
    print("cert check failed:", p.stderr.strip().splitlines()[-1:])
    sys.exit(2)
print("ok")
