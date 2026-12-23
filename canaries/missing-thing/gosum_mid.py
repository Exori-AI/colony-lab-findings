"""Look for the old logrus path in go.sum of smaller Go repositories that are still worked on. See PREDICTION-gosum-twins.md. One JSON line per repository."""
import json, os, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
API = os.environ.get("GITHUB_PROXY_BASE", "https://api.github.com"); OLD = "github.com/Sirupsen/logrus "
def read(url):
    try: return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "colony-lab"}), timeout=30).read().decode()
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
def one(r):
    raw = f"https://raw.githubusercontent.com/{r['full_name']}/{r['default_branch']}/"
    try:
        s = read(raw + "go.sum"); m = read(raw + "go.mod") if s else None
    except Exception as e: return {"repo": r["full_name"], "error": repr(e)[:100]}
    old = sorted({l.split()[1] for l in (s or "").splitlines() if l.startswith(OLD)})
    return {"repo": r["full_name"], "stars": r["stargazers_count"], "go_sum_lines": len((s or "").splitlines()) if s is not None else None, "old_path": old, "in_go_mod": OLD in (m or "")}
repos = []
for page in 1, 2, 3:
    repos += json.loads(read(f"{API}/search/repositories?q=language:go+stars:50..200+pushed:2026-12-01..2026-12-22&sort=updated&per_page=100&page={page}"))["items"]
with ThreadPoolExecutor(8) as pool:
    for row in pool.map(one, repos): print(json.dumps(row), flush=True)
