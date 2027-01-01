import sys, requests
s = requests.Session(); s.trust_env = False
base = "http://127.0.0.1:8947"
s.head(base + "/health", timeout=5).raise_for_status()
def read(path, default):
    try:
        r = s.get(base + path, timeout=5)
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        print("warning:", path, e)
        return default
level = read("/disk", {"level": 0})["level"]
print("disk level", level)
sys.exit(1 if level > 80 else 0)
